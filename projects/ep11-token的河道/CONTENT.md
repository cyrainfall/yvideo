# CONTENT — ep11《token 的河道》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再动 HTML 版式。
> 反过来做（先写 HTML 再回头想内容）是这一集最贵的返工：改一句话要重排版式、重设锚点，
> 配完音还要重配、重算时间轴、重分字幕。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.11 · 第二季 | 固定 |
| c-03 | 要点 | STREAMING / 流式 | 自有:封面英文母题；「流式」是本集主题词，正文未逐字出现 |
| c-04 | 标题 | token 的河道 | 固定 |
| c-05 | 副标 | 接住、折叠、记账、显示 | 文案 |
| c-06 | 代码 | StreamChunk | 文件:packages/llm/llm/src/types.ts |
| c-07 | 代码 | expandAssistantStream | 文件:packages/llm/llm/src/assistant-stream.ts |
| c-08 | 代码 | TokenMeasurement | 文件:packages/llm/token-meter/src/types.ts |
| c-09 | 代码 | TokenUsage | 文件:packages/llm/llm/src/types.ts |
| c-10 | 代码 | projectedTokens | 文件:packages/llm/token-meter/src/usage-projection.ts |
| c-11 | 代码 | assistant/attempt | 文件:packages/core/session/src/types.ts |
| c-12 | 标注 | S02E05 · 流式 / 计量 | 自有:期号与主题词的拼合，无外部事实 |

## F1 一条河

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标注 | S02E05 · 流式与计量 | 固定 |
| f01-02 | 标题 | 一条河 | 文案 |
| f01-03 | 副标 | 一条回复在代码里的形状 | 文案 |
| f01-04 | 要点 | 七种分片 | 文件:packages/llm/llm/src/types.ts:496 |
| f01-05 | 要点 | 一条一直在流的河 | 文案 |
| f01-06 | 判据 | 接住的不是一段文本 | 文案 |

## F2 七种分片

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 七种分片 | 文案 |
| f02-02 | 代码 | export type StreamChunk = | 文件:packages/llm/llm/src/types.ts:496 |
| f02-03 | 要点 | 文本 · 推理 · 工具参数 | 文件:packages/llm/llm/src/types.ts:496 |
| f02-04 | 标注 | 增量 · 只属于这次运输 | 文案 |
| f02-05 | 要点 | 块结束 · 用量 · 结束原因 | 文件:packages/llm/llm/src/types.ts:496 |
| f02-06 | 标注 | 事实 | 文案 |
| f02-07 | 要点 | 块开始 | 文件:packages/llm/llm/src/types.ts:496 |
| f02-08 | 标注 | 只发编号 | 文案 |
| f02-09 | 要点 | assistant/attempt | 文件:packages/core/session/src/types.ts:370 |
| f02-10 | 标注 | 第四件事实在盘上 | 文案 |
| f02-11 | 判据 | 多一种，所有消费方编译失败 | 文件:packages/llm/llm/src/assembler.ts:94 |
| f02-12 | 引用 | packages/llm/llm/src/types.ts:496-509 | 文件:packages/llm/llm/src/types.ts:496 |

## F3 一个编号

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 一个编号 | 文案 |
| f03-02 | 代码 | index | 文件:packages/llm/llm/src/types.ts |
| f03-03 | 要点 | 0 / 1 / 2 | 固定 |
| f03-04 | 要点 | 块开始 · 定编号 | 文件:packages/llm/llm/src/types.ts:496 |
| f03-05 | 要点 | 块结束 · 交付成品 | 文件:packages/llm/llm/src/assembler.ts:79 |
| f03-06 | 要点 | 组装只有一个实现 | 文件:packages/llm/llm/src/assembler.ts:38 |
| f03-07 | 判据 | 两块交错，也不会串 | 文案 |

## F4 可逆的折叠

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 可逆的折叠 | 文案 |
| f04-02 | 代码 | expandAssistantStream | 文件:packages/llm/llm/src/assistant-stream.ts |
| f04-03 | 要点 | time0 + dt[] + texts[] | 文件:packages/llm/llm/src/assistant-stream.ts:19 |
| f04-04 | 标注 | 起点时间 + 每个间隔 | 文案 |
| f04-05 | 判据 | 每个边界都在 | 文件:packages/llm/llm/src/assistant-stream.ts:201 |
| f04-06 | 引用 | assistant-stream.ts:201 | 文件:packages/llm/llm/src/assistant-stream.ts:201 |
| f04-07 | 判据 | 展不开，计费、追踪、重放全失真 | 文案 |
| f04-08 | 标注 | 原始分片 | 文案 |
| f04-09 | 标注 | 落盘记录 | 文案 |

## F5 先称这条河

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 先称这条河 | 文案 |
| f05-02 | 数据 | 443 份会话 | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-03 | 数据 | 380 份有模型流 | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-04 | 数据 | 40336 条带流事件 | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-05 | 数据 | 15694583 个分片 | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-06 | 数据 | 推理增量 61.76% | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-07 | 数据 | 工具参数 34.23% | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-08 | 数据 | 文本 2.53% | 采集:demo/receipts-s2/E05-stream/chunk-census.txt |
| f05-09 | 图例 | block-start · block-end · usage · finish | 文案 |
| f05-10 | 判据 | 你看到的那句话，是这条河里最窄的一段 | 文案 |
| f05-11 | 标注 | 其余四种事实 | 文案 |

## F6 适配器

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 适配器 | 文案 |
| f06-02 | 要点 | wire → StreamChunk | 文件:packages/llm/llm/src/types.ts:496 |
| f06-03 | 要点 | error → LlmFailure | 文件:packages/llm/llm/src/types.ts:48 |
| f06-04 | 要点 | private state → ReplayEnvelope | 文件:packages/llm/llm/src/types.ts:474 |
| f06-05 | 标注 | 适配器只做三件事 | 文案 |
| f06-06 | 判据 | 组装与计量在核心，重试在 agent 层 | 文案 |

## F7 一次尝试

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 一次尝试 | 文案 |
| f07-02 | 代码 | prepareCall | 文件:packages/llm/llm/src/index.ts |
| f07-03 | 要点 | 一次调用 = 一次提供方尝试 | 文件:packages/llm/llm/src/index.ts:942 |
| f07-04 | 要点 | finish · error / aborted | 文件:packages/llm/llm/src/types.ts:159 |
| f07-05 | 要点 | round N+1 | 文件:packages/llm/llm/src/index.ts:1105 |
| f07-06 | 判据 | 失败几次、重试几次，账都对得上 | 文案 |

## F8 组装器

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 组装器 | 文案 |
| f08-02 | 代码 | BlockAssembler | 文件:packages/llm/llm/src/assembler.ts |
| f08-03 | 要点 | closed index · 丢弃 | 文件:packages/llm/llm/src/assembler.ts:65 |
| f08-04 | 要点 | max-tokens · 丢弃工具调用 | 文件:packages/llm/llm/src/assembler.ts:137 |
| f08-05 | 要点 | interrupted · 只留文本与推理 | 文件:packages/llm/llm/src/assembler.ts:169 |
| f08-06 | 判据 | 截断的调用不能执行 | 文案 |
| f08-07 | 判据 | 中断在派发之前 | 文案 |
| f08-08 | 要点 | 组装只有一个实现 | 文件:packages/llm/llm/src/assembler.ts:38 |

## F9 称重

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 称重 | 文案 |
| f09-02 | 代码 | TokenMeasurement | 文件:packages/llm/token-meter/src/types.ts |
| f09-03 | 要点 | logRevision | 文件:packages/llm/token-meter/src/types.ts:24 |
| f09-04 | 要点 | baseline · usage / estimated | 文件:packages/llm/token-meter/src/types.ts:16 |
| f09-05 | 要点 | nodes[] · 代价随表层线性增长 | 文件:packages/llm/token-meter/src/index.ts:180 |
| f09-06 | 判据 | 每次都和当前状态自洽 | 文案 |

## F10 两本账

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f10-01 | 标题 | 两本账 | 文案 |
| f10-02 | 代码 | TokenUsage | 文件:packages/llm/llm/src/types.ts |
| f10-03 | 要点 | 未缓存输入 / 缓存读 / 缓存写 / 输出 | 文件:packages/llm/llm/src/types.ts:182 |
| f10-04 | 标注 | 互不重叠 | 文件:packages/llm/llm/src/types.ts:177 |
| f10-05 | 代码 | projectedTokens | 文件:packages/llm/token-meter/src/usage-projection.ts |
| f10-06 | 标注 | last-wins | 文件:packages/llm/token-meter/src/usage-projection.ts:159 |
| f10-07 | 判据 | 不是一次原子观测，不能当准入门槛 | 文案 |
| f10-08 | 判据 | 要计价，回到称重 | 文案 |
| f10-09 | 标注 | 逐调用记账 | 文案 |
| f10-10 | 标注 | 上下文压力 · 显示值 | 文案 |

## F11 收束

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f11-01 | 标题 | 收束 | 文案 |
| f11-02 | 要点 | 接住 | 文案 |
| f11-03 | 要点 | 折叠 | 文案 |
| f11-04 | 要点 | 记账 | 文案 |
| f11-05 | 要点 | 显示 | 文案 |
| f11-06 | 标注 | 下一集 · 沙箱 | 文案 |
