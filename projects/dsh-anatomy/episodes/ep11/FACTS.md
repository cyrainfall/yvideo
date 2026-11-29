# FACTS — ep11《token 的河道》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-29 的工作区读取；复核命令一律在 DSH 仓库根执行。
本机收据在 `demo/receipts-s2/E05-stream/`，重跑命令见第七节。

## 一、七种分片与四件事实

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| `StreamChunk` 是**封闭七变体**联合：`block-start` / `text-delta` / `reasoning-delta` / `tool-call-delta` / `block-end` / `usage` / `finish` | `packages/llm/llm/src/types.ts:496-509` | `sed -n '496,509p' packages/llm/llm/src/types.ts` |
| `block-start` 带 `index` 与 `blockType`；三种 delta 都带 `index`，`tool-call-delta` 还带 `id` 与可选的 `name`；`block-end` 直接携带组装好的 `ContentBlock` | 同上 | 同上 |
| 联合封闭：消费方的 `switch` 以 `assertNever` 收尾，新增变体会在每个消费方编译失败 | `packages/llm/llm/src/assembler.ts:94`；`packages/llm/llm/src/assistant-stream.ts:174` | `sed -n '90,96p' packages/llm/llm/src/assembler.ts` |
| `finish` 携带 `FinishReason`，成功响应还可带 `ReplayEnvelope` | `packages/llm/llm/src/types.ts:503-508`；`packages/llm/llm/src/types.ts:474-493` | `sed -n '474,509p' packages/llm/llm/src/types.ts` |
| `FinishReason` 的已知五态：`stop` / `tool-calls` / `max-tokens` / `aborted` / `error` | `packages/llm/llm/src/types.ts:159-172` | `sed -n '159,172p' packages/llm/llm/src/types.ts` |
| 第四件事实不在流里：`assistant/attempt` 是会话事件，载荷是 `{ turn, step, stream }` | `packages/core/session/src/types.ts:370` | `sed -n '364,372p' packages/core/session/src/types.ts` |
| agent loop 在每次尝试结束时追加 `assistant/attempt`（失败 / 中断 / 正常三条路径都追加） | `packages/core/agent-loop/src/agent.ts:512-519,535-537` | `sed -n '505,540p' packages/core/agent-loop/src/agent.ts` |

## 二、折叠与展开

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 落盘的是紧凑记录 `AssistantStreamRecord`：`text-chunks` / `reasoning-chunks` / `tool-call-chunks` / `chunk` | `packages/llm/llm/src/assistant-stream.ts:19-45` | `sed -n '19,45p' packages/llm/llm/src/assistant-stream.ts` |
| 连续同块增量压成一条：`time0` + 每个成员之间的精确间隔 `dt[]` + 成员数组（`texts` 或 `args`） | `packages/llm/llm/src/assistant-stream.ts:110-130,137-170` | `sed -n '105,175p' packages/llm/llm/src/assistant-stream.ts` |
| 折叠**不合并 token 边界**：每个原始 delta 仍是成员数组里的一项，`dt` 逐项保留 | 同上 | 同上 |
| 展开函数 `expandAssistantStream()` 逐条校验记录，按 `time0 + dt[i]` 重算每个成员的时间戳，还原精确序列 | `packages/llm/llm/src/assistant-stream.ts:201-240` | `sed -n '201,240p' packages/llm/llm/src/assistant-stream.ts` |
| 回归测试：折叠再展开必须与原分片序列 `toStrictEqual` | `packages/llm/llm/tests/assistant-stream.spec.ts:66` | `sed -n '55,68p' packages/llm/llm/tests/assistant-stream.spec.ts` |
| 畸形记录在展开时抛 `TypeError`，不静默降级 | `packages/llm/llm/src/assistant-stream.ts:455`；测试 `tests/assistant-stream.spec.ts:237` | `sed -n '230,240p' packages/llm/llm/tests/assistant-stream.spec.ts` |
| `AssistantStreamAccumulator` 每次 `push` 都深冻结快照，耗时用安全整数校验 | `packages/llm/llm/src/assistant-stream.ts:99-199` | `sed -n '99,120p' packages/llm/llm/src/assistant-stream.ts` |

## 三、适配器与 core 的分工

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 一次调用 = 一次提供方尝试；适配器禁用库重试，恢复在 agent 层另开持久带编号轮次 | `packages/llm/llm/README.md:12,183` | `sed -n '180,186p' packages/llm/llm/README.md` |
| 适配器抛错由 `LlmRuntime` 规范化成**终态** `finish`（`error` 或 `aborted`），不把异常漏给消费方 | `packages/llm/llm/src/index.ts:1105-1124,1169-1178` | `sed -n '1169,1178p' packages/llm/llm/src/index.ts` |
| 失败对象是与提供方无关的 `LlmFailure`：`message` / `code` / 可选 `status` / `providerRetryAfterMs` / `requestId` | `packages/llm/llm/src/types.ts:48-66` | `sed -n '48,66p' packages/llm/llm/src/types.ts` |
| `ReplayEnvelope` 是可重放的不透明状态：`response` 响应级 + 可选 `blocks` 逐块，按 index 对齐，长度不匹配整份丢弃 | `packages/llm/llm/src/types.ts:474-493` | `sed -n '474,493p' packages/llm/llm/src/types.ts` |
| 适配器代际绑定：`prepareCall()` 解析出的调用只能派发一次，复用或配置不符抛 `INVALID_PREPARED_CALL` | `packages/llm/llm/src/index.ts:942-988`；错误码 `packages/llm/llm/src/error.ts:44` | `sed -n '942,990p' packages/llm/llm/src/index.ts` |

## 四、组装器的丢弃规则

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `BlockAssembler` 是全库唯一的组装算法；agent loop 边喂分片边记原始流 | `packages/llm/llm/src/assembler.ts:1-47` | `sed -n '1,47p' packages/llm/llm/src/assembler.ts` |
| 已被 `block-end` 关闭的 index，再来的 delta **直接忽略**（畸形流），第一次关闭生效 | `packages/llm/llm/src/assembler.ts:65,71,79-81` | `sed -n '60,84p' packages/llm/llm/src/assembler.ts` |
| `max-tokens` 截断：丢弃每个工具调用，并在同位置裁剪 `ReplayEnvelope` 的逐块条目 | `packages/llm/llm/src/assembler.ts:130-150`；测试 `tests/assembler.spec.ts:125-145` | `sed -n '130,152p' packages/llm/llm/src/assembler.ts` |
| 中断收尾 `interruptedBlocks()` 只留 text / reasoning 且非空白，工具调用一律省略——中断先于派发，保留它就得伪造结果 | `packages/llm/llm/src/assembler.ts:163-181` | `sed -n '163,181p' packages/llm/llm/src/assembler.ts` |
| 流没有 `finish` 就结束，`finish` 读作 `{ kind: 'stop' }` | `packages/llm/llm/src/assembler.ts:189-192` | `sed -n '186,196p' packages/llm/llm/src/assembler.ts` |

## 五、计量：可重放快照

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `measure(session, requestHeader?)` 沿持久尾部重放；返回 `logRevision` / `baseline` / `surfaceDeltaTokens` / `totalTokens` / `surfaceTokens` / `nodes` | `packages/llm/token-meter/src/index.ts:151-220` | `sed -n '151,220p' packages/llm/token-meter/src/index.ts` |
| `TokenMeasurement` 是不可变快照，带消费到的事件数；`TokenSurfaceNode` 是 `{ seq, tokens, heuristicTokens }` | `packages/llm/token-meter/src/types.ts:16-53` | `sed -n '16,53p' packages/llm/token-meter/src/types.ts` |
| 基线三态：`none` / `estimated` / `usage`；只有最近一次成功调用的请求信封与当前一致、且用量不低于完整锚点，才用 `usage` | `packages/llm/token-meter/src/index.ts:169-205` | 同上 |
| 每次 `measure()` 都克隆当前表层节点，代价 O(surface)；注释原文 "measurement is O(surface)" | `packages/llm/token-meter/src/index.ts:180-188` | 同上 |
| 返回值深冻结，调用方拿不到可变的内部状态 | `packages/llm/token-meter/src/index.ts:210` | 同上 |

## 六、两本账：TokenUsage 与显示值

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `TokenUsage` 字段：`inputTokens` / `outputTokens` / 可选 `totalTokens` / `cacheReadTokens` / `cacheWriteTokens` / `reasoningTokens` | `packages/llm/llm/src/types.ts:182-196` | `sed -n '176,196p' packages/llm/llm/src/types.ts` |
| **计数互不重叠**：`inputTokens` 只含未缓存输入；缓存读、缓存写单列；计费输入是三者之和 | `packages/llm/llm/src/types.ts:176-181`；`docs/subsystems/llm-streaming.md:344` | 同上 |
| `reasoningTokens` 只作说明，已含在 `outputTokens` 里，总额不得再加一次 | `docs/subsystems/llm-streaming.md:344` | 同上 |
| `contextPressure()` 只读最新采样：未缓存输入 + 缓存读 + 缓存写，**不含输出** | `packages/llm/token-meter/src/index.ts:127-138`；`src/projection.ts:28-40` | `sed -n '127,138p' packages/llm/token-meter/src/index.ts` |
| `projectedTokens` = 最新采样 + 表层之后的带符号增减，last-wins；字段故意不是一次原子观测 | `packages/llm/token-meter/src/usage-projection.ts:159-162,209` | `sed -n '155,165p;200,212p' packages/llm/token-meter/src/usage-projection.ts` |
| 压缩不报 usage：`pressureTokens` 不动，`projectedTokens` 必须下降——这正是该字段存在的理由（测试钉死） | `packages/llm/token-meter/tests/token-usage-projection.spec.ts:480-495` | `sed -n '478,496p' packages/llm/token-meter/tests/token-usage-projection.spec.ts` |
| 反模式：把 `projectedTokens` 当准入门槛——换模型时会把新容量与旧压力配在一起 | 知识库 ch31「反模式」；代码侧见 `usage-projection.ts:159` 的 last-wins 定义 | — |

## 七、现场演示收据（已录，可重跑）

| 收据 | 内容 | 重跑 |
|---|---|---|
| `demo/receipts-s2/E05-stream/chunk-census.txt` | 本机 443 份会话（380 份有模型流）全部展开：40336 条带流事件（成功结算写 `assistant/message`，失败/中断写 `assistant/attempt`；同一次调用不会两边都写）→ 15694583 个分片。类型分布：`reasoning-delta` 9693706（61.76%）、`tool-call-delta` 5372396（34.23%）、`text-delta` 397843（2.53%）、`block-start` 75391（0.48%）、`block-end` 75238（0.48%）、`finish` 40307（0.26%）、`usage` 39702（0.25%）。落盘记录：`chunk` 230638 / `tool-call-chunks` 44428 / `reasoning-chunks` 27584 / `text-chunks` 4850。结束原因：`tool-calls` 35647 / `stop` 3375 / `error` 1275 / `max-tokens` 10。另附一条 33 片回复的展开骨架 | `python3 probe/stream_census.py --sample 0` |

## 与策划案 / 知识库的出入（改稿依据）

- **「四件事实」的位置**：策划案把 `assistant/attempt` 与另外三件并列。核对后：前三件是
  `StreamChunk` 的成员，`assistant/attempt` 是会话事件（`session/src/types.ts:370`）。
  旁白改为「三件在流里，一件在盘上」，不把它们说成同一个联合。
- **「组装 / 重试 / 计量全在 core」**：组装（`BlockAssembler`）与计量（`TokenMeter`）在 core；
  **重试不在 core 本体**，在可选包 `@deepseek-ai/dsh-llm-retry`，由 agent 步骤边界执行。
  旁白说「组装和计量在 core，重试在 agent 层」，不说「重试也在 core」。
- **分布数字是快照**：443 份会话、15694583 个分片是 2026-11-29 16:26 的读取结果；
  会话会继续增长，重跑数字会变。旁白与屏幕都按「这一刻」讲，不写成常量。
