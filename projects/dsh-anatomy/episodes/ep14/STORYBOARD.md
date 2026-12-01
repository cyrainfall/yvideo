# STORYBOARD — ep14《两个程序的世界》

每帧：画面在讲什么 · 屏幕上出现什么 · 事实出处。屏上文字以 `CONTENT.md` 为准，这里只记版式与揭示顺序。
帧内时间码注释写的是**帧内本地时间**（与 `generated/voice_takes.json` 的句子起点一致），G8 会核；
初稿时点为设计值，`make captions` 后按实测校准。

## 视觉总纲

- Substrate：墨底、暖白、1px 发丝线；每帧只有一个蓝焦点（DeepSeek 蓝 `#4D6BFE`）。
- 本集主图形：**一条竖着的中缝**。画面中间一条 1px 竖线贯穿整集，左侧永远是 Host，右侧永远是 Client。
  这条线在前四帧是「断的」（两边对不上），到 F5 现场演示那一刻，才有一根蓝线跨过去。
  这是整集唯一的隐喻，不加第二个。
- 帧类型：F1 两个尺寸、F2 一条正道、F3 打包时就拦下、**F4 名字怎么变**、F5 跨过去、
  F6 失败只有一个形状、F7 不冒充、F8 改约定，按顺序。
- 动效只做揭示：说到哪个词才放出哪个元素；进度发丝线覆盖整帧。等宽数字用 JetBrains Mono。
- 数字纪律：屏上所有数字都能在 `demo/receipts-s2/E08-remote/sources.txt` 里查到。
  凡是「随环境而变」的数（比如某个查询返回几条）一律不上屏——只上「构建期确定、可复核」的数。

## F1 — 两个尺寸

- 画面：中缝一条竖线把画布劈开。左侧顶部一行等宽 `8541`（大字号，暖白），下方小字「左边那一份」；
  右侧顶部 `3515`，下方「右边那一份」。两数下方各一条横向刻度尺，长度按比例——左边明显更长。
  中缝线上压一个小方块，写着 `files: []`，方块上下各一条短线指向左右两边，意思是「这一份里什么都没有」。
  右下角一行小字：`tsconfig.json`。
- 揭示：0.00 中缝与两侧标题；~2 左 `8541`；~4 右 `3515`；~6 两条刻度尺；~9 `files: []` 方块；~12 判据句。
- 出处：`tsconfig.json:5-8`（`files: []` 与「永远不要摊平」注释）；两个文件数由
  `sources.txt` 的 C1 段（`tsc --listFilesOnly | wc -l`）实测。

## F2 — 一条正道

- 画面：中缝不动。左右两侧各一条竖直的刻度纹理（只表示「很多条」，不承载任何字）；
  中段各落**一行代表性代码**：左边「源码」下 `export function Remote<`，右边「生成物」下 `'fileReferences/list': (agentId: SessionId`。
  两列之间**没有连线**——它们不是互相同步的两份东西，而是同一份东西的两次投影。
  正中一行大字 `264`，压在中缝上（数字垫在底色之上，中缝从它后面穿过），两侧各一条短引线。
  底部一行三个计数：「44 个包」「31 条流」「233 条一元」，后两个下面各挂一个标签「流」「一问一答」。
- 揭示：0.00 标题；2.16 中缝；7.06 左刻度与「源码」、7.8 左代码；10.01 中央 `264`；13.29 右刻度与「生成物」；
  20.31 两侧刻度提亮（「一个不多一个不少」）；26.32 右代码；35.49→40.6 三个计数依次落；44.50 `31 条流` 单独亮一下。
- 取舍：原设计是「装饰器清单 / 端点清单各排一列」，实际改成**刻度纹理 + 一条代表行**——
  因为整屏排满等宽行在 1080p 下会糊成纹理，且 `@Remote` 逐行重复十几次没有信息增量。
- 出处：`sources.txt` C2（264 装饰器 / 44 包 / 31 流装饰器）、C3（264 端点 / 31 流 / 233 一元）；
  端点写法 `packages/api/session-controller/lib/typert.remote-client.d.ts:47`。

## F3 — 打包时就拦下

- 画面：六行等宽报错原文，从上到下逐行落下，每行左边一个细叉（不用红色，用 `line-strong`）。
  行文是生成器真的会打出来的话：
  `generic Remote methods are not supported`
  `Remote parameters must use identifier bindings`
  `Remote parameters cannot be rest parameters`
  `Remote parameters cannot have default values`
  `Remote cancellation must use a parameter named signal with the global AbortSignal type`
  `non-JSON class parameter Agent requires a TypertLookupMap entry`
  落完之后，右侧浮出一行小字「打包的时候，不是调用的时候」，与第一行齐平。
- 揭示：0.00 标题「打包时就拦下」；~2 第一行；~4 第二行；~5.5 第三行；~7 第四行；~8.5 第五行；~10 第六行；~13 右侧小字。
- 出处：`packages/typert/generator/src/analyzer.ts:1144,1157,1159,1160,1163-1172,1198`；
  测试 `packages/typert/generator/tests/remote-model.spec.ts:870-915`。

## F4 — 名字怎么变 ★本集的图形核心

- 画面：中缝两侧各一段代码，左侧 Host、右侧 Client，同一行高对齐。
  左：`list(agent: Agent, query: string, signal: AbortSignal)`
  右：`list(agentId: SessionId, query: string, signal?: AbortSignal)`
  右侧代码分三行，`agentId:` 落在第 2 行，与左侧 `agent: Agent,` 同一水平线；
  一个蓝色方括号沿这条水平线从 `agent` 末端跨到 `agentId` 起点，两端各一根短竖线——
  **整集唯一一次蓝线跨界**，且只跨这一个词。（画在字下面，不穿字：穿字会读成删除线。）
  下方浮出一张只有三行的小表（等宽）：`agent` / `session` / `workspaceFileScope`，表头写 `TypertLookupMap`。
  表第三行被引线连到一行登记语句：`wire: 'workspaceFileScopeId'`。
- 揭示：0.00 标题「名字怎么变」；~2 左行代码；~3.5 右行代码；~5 两个框；~7 蓝线跨过；
  ~9.5 三个键的表；~12 `wire:` 那一行；~14 判据句。
- 出处：`packages/api/session-controller/src/file-references.ts:34-37`（左）；
  `packages/api/session-controller/lib/typert.remote-client.d.ts:47`（右）；
  `packages/core/agent/src/types.ts:28-36`、`packages/core/session/src/index.ts:97-101`、
  `packages/api/workspace-files/src/index.ts:92-97`（三个键）；
  `packages/api/workspace-files/src/index.ts:242-249`（`wire:` 字段）。

## F5 — 跨过去 ★本集的核心演示

- 画面：**照着真调用做**。中缝右侧（Client 侧）先亮起一行请求：`POST /api/fileReferences/list`，
  下面一行 `agentId`（真值是会话编号，屏上不印具体 id——它随环境而变）。一条蓝线从左向右跨过中缝，进入左侧 Host；
  左侧依次亮起三格：`lookup agent` → `resolve` → `fileReferences.list`，三格之间是短横线。
  然后一条返回线从右往左回来，落在右侧一个方框里：`200 ok`，方框下方一行小字「一串候选路径」。
  帧末，同一位置把 `agentId` 换成一个不存在的编号，返回方框变成 `200 ok` 但内容是失败，
  里面一行 `session/not-found`——**同一个端点，成功和失败长在同一个信封里**。
- 揭示：0.00 标题「跨过去」；~2 请求行；~4 蓝线跨过；~6 三格逐个亮；~9 返回线；~11 成功方框；
  ~14 换成不存在的编号；~16 失败方框与 `session/not-found`；~18 判据句。
- 出处：`demo/receipts-s2/E08-remote/capture.txt` 第 2 节（两行：`→ 200 ok` 与
  `→ 200 error.code=session/not-found`）；`packages/typert/generator/src/analyzer.ts:1180`
  （lookup 参数不许可选，正是这一发能成立的约束）。
- **这一帧必须看起来像在操作**：请求真的发出去、响应真的回来。不要做成静态示意图。

## F6 — 失败只有一个形状

- 画面：三行大号等宽 `code` 竖排。每行左侧一组发丝刻度：第一行与第三行各**两条刻度并被一根竖杠并到一起**，
  第二行只有一条——五次错法、三个码的收敛关系直接长在刻度上。
  底部一条发丝线，线下三个带单位的数：「109 个码」「22 个前缀」「gateway 占 24」；再下一行判据「五个错法，三个码」。
- 揭示：0.00 标题；6.0/7.2/8.4 三行码依次落；10.27→16.4 五条刻度依次伸出；18.72/19.3 两处合并竖杠；
  23.76 底部发丝线；24.3→25.9 三个数与判据。
- 取舍：原设计是「中文错法标签 + 对应的码」，实际**去掉了中文标签**——那五句话不在 `CONTENT.md` 上，
  上屏就是清单外的新字（G10 会红），正确做法是让旁白说那五句（口播确实说了），屏幕只留可回链的码。
  「22 个域」也改成「22 个前缀」：旁白在 6.00 已经把「斜杠前后」讲成前缀与错误位置，屏幕上再出现「域」等于给一个没定义的词。
- 出处：`capture.txt` 第 3 节（五行）；`sources.txt` C5（109 / 22 / 24）；
  `packages/api/gateway/src/index.ts:1493-1506`（唯一的折叠点）。

## F7 — 不冒充

- 画面：中缝右侧一行 `POST /api/session/nosuch`，箭头指向一个空框，框里只有 `404`（大字）与 `not found`
  （等宽小字）——**没有信封**。空框用虚线边，与 F5 那个实心响应框形成对照。
  下方另起一行：`GET /api/remote.mux`，箭头指向 `101`，旁边小字「WebSocket」。
  最下面一行发丝线：「不是远程调用的东西，不冒充远程调用」——与口播同句。
- 揭示：0.00 标题「不冒充」；~2 `nosuch` 请求行；~4 虚线空框与 `404`；~6 `not found`；~8 `remote.mux` 行；~10 `101`；~12 判据句。
- 出处：`capture.txt` 第 4 节（404）与第 5 节（101 / 401）；
  `packages/api/gateway/src/stream-protocol.ts:6-7`（mux 路径）；`docs/api-gateway.md:164`（边界原文）。

## F8 — 改约定，按顺序

- 画面：中缝消失，画布回到整幅。左侧一条竖直的构建链，四段从上到下：`source-only Host 分析` →
  `Host 编译` → `Client 编译` → `Web 构建`，段间箭头单向。链右侧一个方框写 `pnpm run build:lib`。
  下方一条横带，左边写「4 个包只有 `lib/`，没有 `src/`」，右边写「15 个端点没有源」——
  两个数之间一个箭头，表示前者导致后者。
  帧末，横带淡出，中央浮出下一集的钩子：「wire 的另一头，浏览器那一半自己怎么长？」右下角小字 `EP15`。
- 揭示：0.00 标题「改约定，按顺序」；~2 四段链逐段落下；~6 `build:lib` 方框；~8 横带两数；~11 箭头；
  ~14 横带淡出、钩子浮出；~17 `EP15`。
- 出处：`docs/api-gateway.md:102`（Host 先行）、`:154-160`（改契约才重建、干净工作区不能跳过 Host 段）；
  `sources.txt` C3（`stale_packages=4`、15 = 279 − 264）。

## 事实核对

屏幕上出现的每个事件名、行号、字段、数字都必须能找到出处（仓库路径 + 行号，或本机真实收据）。

| 画面 | 上屏内容 | 出处 |
|---|---|---|
| F1 | `8541` | `sources.txt` C1（`tsc -p tsconfig.host.json --listFilesOnly \| wc -l`） |
| F1 | `3515` | `sources.txt` C1（`tsc -p tsconfig.client.json --listFilesOnly \| wc -l`） |
| F1 | `files: []` | `tsconfig.json:5-8` |
| F2 | `264` / `44 个包` / `31 条流` / `233 条一元` | `sources.txt` C2、C3 |
| F2 | `@Remote` | `packages/typert/protocol/src/index.ts:278-296` |
| F2 | `'fileReferences/list'` | `packages/api/session-controller/lib/typert.remote-client.d.ts:47` |
| F3 | 六行报错原文 | `analyzer.ts:1144,1157,1159,1160,1163-1172,1198` |
| F4 | `list(agent: Agent, query: string, signal: AbortSignal)` | `packages/api/session-controller/src/file-references.ts:34-37` |
| F4 | `list(agentId: SessionId, query: string, signal?: AbortSignal)` | `packages/api/session-controller/lib/typert.remote-client.d.ts:47` |
| F4 | `agent` / `session` / `workspaceFileScope` | `core/agent/src/types.ts:28-36`、`core/session/src/index.ts:97-101`、`api/workspace-files/src/index.ts:92-97` |
| F4 | `wire: 'workspaceFileScopeId'` | `packages/api/workspace-files/src/index.ts:242-249` |
| F5 | `200 · ok: true` 与 `200 · ok: false` / `session/not-found` | `capture.txt` 第 2 节 |
| F6 | 五个错法 → 三个码 | `capture.txt` 第 3 节 |
| F6 | `109` / `22` / `24` | `sources.txt` C5 |
| F7 | `404` / `not found` | `capture.txt` 第 4 节 |
| F7 | `101` / `WebSocket` | `capture.txt` 第 5 节；`stream-protocol.ts:6-7` |
| F8 | 四段构建链 | `docs/api-gateway.md:102` |
| F8 | `4 个包` / `15 个端点` | `sources.txt` C3（`stale_packages=4`；279 − 264 = 15） |
