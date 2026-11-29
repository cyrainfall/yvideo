# EP11 工作区归档 · 状态说明（2026-11-29 19:55 更新）

## 成片

- `projects/ep11-token的河道/renders/ep11.mp4`（系列副本 `renders/ep11-token的河道.mp4`）
- 1920×1080 · 30fps · H.264 + AAC 48k · **3:52.87**（232.867s）· 29.2 MB
- 渲染：2026-11-29 18:56，hyperframes 默认 5 workers，3m21.8s
- 11 帧 / 55 句 / 55 行字幕；时间轴 232.846s，成片实测偏差 +0.021s

## 这一集是什么

EP10 的收尾钩子是「一队 agent 各说各的话，流回来的字节长什么样」——本集接住它：
**模型吐出的那条「河」，代码里怎么接、怎么数、怎么重放？**

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 一条河 | 接住的不是一段文本，是一条一直在流的河 | 12.5s |
| 02 七种分片 | 三种增量 + 三种流内事实 + 块开始；第四件事实 `assistant/attempt` 在盘上 | 24.6s |
| 03 一个编号 | 交错增量靠 `index` 归位；`block-end` 交付成品；组装只有一个实现 | 17.3s |
| 04 可逆的折叠 | 连续增量压成 `time0 + dt + members`；`expandAssistantStream()` 严格还原 | 22.8s |
| 05 先称这条河 | 本机 443 份会话 / 380 有流 / 40336 条事件 / 15694583 个分片；文本只占 2.53% | 28.1s |
| 06 适配器 | 只做三件事：wire→StreamChunk、error→LlmFailure、私有回放→ReplayEnvelope | 20.6s |
| 07 一次尝试 | 一次调用 = 一次提供方尝试；适配器不重试；重试在 agent 层另开编号轮次 | 21.7s |
| 08 组装器 | 关掉的 index 再来的 delta 丢掉；max-tokens 丢工具调用；中断只留文本/推理 | 25.1s |
| 09 称重 | `TokenMeasurement` 每次从日志尾部重放；baseline 只有 usage / estimated | 22.5s |
| 10 两本账 | `TokenUsage` 计数互不重叠；`projectedTokens` 是 last-wins 显示值，不是闸门 | 25.7s |
| 11 收束 | 接住 / 折叠 / 记账 / 显示；钩子 → 沙箱 | 11.9s |

## 现场收据（真跑过）

- `receipts-s2/E05-stream/chunk-census.txt`：本机 443 份会话（380 份有模型流）全部展开——
  `assistant/message` / `assistant/attempt` 共 40336 条带流事件 → 15694583 个分片。
  类型分布：`reasoning-delta` 9693706（61.76%）、`tool-call-delta` 5372396（34.23%）、
  `text-delta` 397843（2.53%）、`block-start` 75391（0.48%）、`block-end` 75238（0.48%）、
  `finish` 40307（0.26%）、`usage` 39702（0.25%）。落盘记录：`chunk` 230638 /
  `tool-call-chunks` 44428 / `reasoning-chunks` 27584 / `text-chunks` 4850。
  结束原因：`tool-calls` 35647 / `stop` 3375 / `error` 1275 / `max-tokens` 10。
  另附一条 33 片回复的展开骨架。
- 脚本：`probe/stream_census.py`（`python3 probe/stream_census.py --sample 0` 可重跑；
  数字会随新会话增长，收据是录那一刻的快照）

## 校验

- `make verify` 全绿：G1–G8 + G10–G12 + hyperframes check（0 error / 0 warning）
- 验收包：`projects/ep11-token的河道/renders/ep11-review/REVIEW.md`（22 张帧图 + 10 条切点 + 波形 + 字幕账）
- 字幕最密 6.2 音节/秒 1 行（「它在一个字一个字地吐。」，1.82s 短句）；必须复听 0 条；
  ASR 仅 `agent` 一处需要听（F7）
- 封面：`deepseek-whale-girl` 流水线，母题「事件与流」（events-stream / nodes），
  seed 137365784，角色靠右、左侧压暗放标题；围裙鲸鱼印花用 `stamp` 补；
  标题字号 146→120px 以避免压到角色发梢，右侧代码列加 text-shadow
- 发布：`BV1aS1yz2EoG`（2026-11-29 19:52 投稿 · aid 117699585837341）· 分区 科技/计算机技术 ·
  声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`（19:57 已开放浏览，平台时长 233s）

## 与策划案 / 知识库的出入

- 「四件事实」里，`assistant/attempt` 是会话事件（`session/src/types.ts:370`），不在
  `StreamChunk` 联合里；旁白按「三件在流里、一件在盘上」讲。
- 重试不在 `dsh-llm` core 本体，在可选包 `@deepseek-ai/dsh-llm-retry`，由 agent 步骤边界执行；
  旁白说「组装与计量在 core，重试在 agent 层」。
