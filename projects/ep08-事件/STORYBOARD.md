# STORYBOARD — 拆开 DSH · EP08《事件》

每帧：画面在讲什么 · 屏幕上出现什么 · 事实出处。屏上文字以 `CONTENT.md` 为准，这里只记版式与揭示顺序。
帧内时间码注释写的是**帧内本地时间**（与 `generated/voice_takes.json` 的句子起点一致），G8 会核。

## 视觉总纲

- Substrate：墨底、暖白、1px 发丝线；每帧只有一个蓝焦点（DeepSeek 蓝 `#4D6BFE`）。
- 帧类型：F1 断线、F2 三条寿命带、F3 两栏对照、F4/F5 五法账本、F6 决策表、F7 数字与分布、F8 一道门、F9 断链、F10 收束。
- 动效只做揭示：说到哪个词才放出哪个元素；进度发丝线覆盖整帧。

### F1 谁也不认识谁

- 画面：一条水平发丝线从左右两端伸向中间，中间断开；左端 `tool-bash`，右端 `fs-observation-policy`，断口上方悬浮事件名 `fs/write-intent`（本帧唯一蓝）。
- 揭示：0.00 标题；3.47 左端节点（没有一根 import 的线）；6.70 右端节点；9.30 事件名落到断口 + 「不喊人，喊事件名」；14.70 断口下方注；15.6 引用。
- 出处：`packages/fs/fs/src/index.ts:67`（`fs/write-intent` 声明）。

### F2 三种事件，寿命不同

- 画面：三条横带自上而下。会话事件带右侧有一个「日志」竖刻度；agent 带在右端干脆截断；能力带右端是一道门（1px 短竖）。
- 揭示：2.77 第一条；8.04 右侧「日志」刻度亮起；11.24 第二条；17.31 截断处变灰；20.14 第三条 + 门。
- 出处：`docs/architecture.zh.md:73-74`、`:112`。

### F3 为什么不直接调用

- 画面：左右两栏对照。左栏「直接调用」：两个名字之间一条实线，中间打红？不——不用第二色，用一条被切断的线 + `×` 表示必须 import；右栏「事件」：一条名字 `fs/write-intent` 居中，上下各一条短线接「发」「听」。
- 揭示：0.00 左栏；4.26 右栏事件名；9.38 右栏「策略不改工具源码」；13.70 引用。
- 出处：`docs/capability-seams.zh.md:811`、`packages/fs/fs/src/index.ts:67`。

### F4 五种发法：旁听、扇出、接力

- 画面：三行账本。每行：编号 + 中文名 + 等宽模式名 + 一句判据。右侧极简图形：emit 一个点向外淡出、parallel 从一点扇出三条线、serial 一条链上一个点亮。
- 揭示：4.36 emit；9.94 parallel；14.68 serial；18.03 底部判据。
- 出处：`vendor/cordis/src/events.ts:207-238`。

### F5 五种发法：抢答与洋葱

- 画面：上半 `bail`：一道同步闸门，一次问答；下半 `waterfall`：三层嵌套的 1px 方框（不用圆角），最内层是「内置行为」，每层端口标 `next`；返回路径用蓝线包回来。
- 揭示：0.00 bail；4.76 洋葱第一层；9.42 传/不传分叉；14.56 两种用法；20.94 返程蓝线。
- 出处：`vendor/cordis/src/events.ts:250`。

### F6 怎么选，只问两个问题

- 画面：左侧两个问题竖排；右侧一张 4 行决策表（模式 + 答案），只用横线与文字。底部金句。
- 揭示：3.85 问题一；5.14 问题二；6.57 前三行；11.79 serial/bail/waterfall 三行；17.89 金句。
- 出处：五种模式的语义归纳（写作判断；实现见 `vendor/cordis/src/events.ts`）。

### F7 一百条事件，五种分布

- 画面：左侧大字 `100`（蓝），右侧五条水平条按 66/22/9/2/1 长度排开，等宽标签在条端；底部一条 `37` + 会话事件；角标说明表是生成的。
- 揭示：4.27 100；7.00 前三条；13.10 serial/bail；16.80 37；20.80 生成说明。
- 出处：`demo/receipts-s2/E02-events/matrix-count.txt`、`docs/event-producer-consumer.zh.md:12`。

### F8 bail 为什么只有一处

- 画面：一条请求箭头从左进，落在唯一的 gate `webserver/authorize`（蓝），gate 后分成 allow / deny 两条极短出口；gate 上盖一枚「唯一」小戳（等宽小字）。
- 揭示：0.00 gate；3.22 请求箭头；6.19 短路说明；13.41 边界金句；17.02 引用。
- 出处：`packages/host/webserver/src/index.ts:60`、`docs/event-producer-consumer.zh.md:98`。

### F9 漏掉的那一次调用

- 画面：三段链：观察者 →（断）→ 下游 → 内置。断口用一段缺失的线表示；右侧两个计数 `下游 0 次`、`内置 0 次`；底部收据路径。
- 揭示：3.37 观察者；6.76 断口 + next 划掉；11.74 两个 0；15.48 金句。
- 出处：`demo/receipts-s2/E02-events/waterfall-veto.txt`。

### F10 带走什么

- 画面：三行短句对应三张地图，最后一行判据用纸白加重；右下 `NEXT · EP.09`。
- 揭示：0.00 判据；4.15 三行；10.19 协作与卸载；17.53 NEXT。

## 事实核对

| 屏幕 | 出处 |
|---|---|
| `session/event` / `agent/pre-step` / `fs/write-intent` 三域 | `docs/architecture.zh.md:73-74,112` |
| 五种分发与 `next()` | `vendor/cordis/src/events.ts:12-13,207-268` |
| 100 / 66 / 22 / 9 / 2 / 1 / 37 | `demo/receipts-s2/E02-events/matrix-count.txt` |
| bail 只有 `webserver/authorize` | `packages/host/webserver/src/index.ts:60,787`；矩阵 `docs/event-producer-consumer.zh.md:98` |
| 忘 next 时下游 0 / 内置 0、无报错 | `demo/receipts-s2/E02-events/waterfall-veto.txt` |
| fs-observation-policy 经 fs/* 事件挂策略 | `docs/capability-seams.zh.md:811` |
