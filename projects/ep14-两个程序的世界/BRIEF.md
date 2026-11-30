# BRIEF — ep14《两个程序的世界》

- 语言：中文
- 时长目标：**3:45**（硬顶 4:30，系列硬顶 5:00）
- 语气：冷静、精确，像拆一台已经装好的机器；与 EP07–EP13 同一条轨
- 音色：短视频走心男青年解说（本机 Qwen3-TTS `127.0.0.1:8010` + `voice/短视频走心男青年解说.wav` 克隆，见 `doc/配音指导.md` §6.1）
- 这一集要讲清的一件事：**Host 和 Client 不是同一个程序的上下半场，是两个各自编译的程序。中间没有共享内存、没有同一个类型系统，只有一份构建期写死、运行期逐字段校验的契约——所以跨界的每一次调用、每一个失败，都得有名字。**
- 本集必须说清的三点（**顺序即叙事：先演，再说**）：
  1. **两个 program，不是一个**。根 solution 是**故意无程序**的：`files: []`，注释原话是「永远不要摊平成一个 `ts.Program`」。Host 聚合是 8541 个文件，Client 侧 3515 个——差 2.4 倍，因为浏览器那一半不可能看见 Node 的依赖。生成器只用 Host 当唯一种子（`WORKSPACE_TYPERT_FACES = ['host']`），Client 那一侧**不重新分析源码**，它消费 Host 写下的声明。这是整集的地基：不是「一个程序跑在两个地方」，是「两个程序靠一份文件对齐」。
  2. **一条正道**：`@Remote`。源码里 264 个装饰器，生成物里 264 个端点（44 个包，31 条流 / 233 条一元）——两个数相等不是巧合，是每次构建都核对过的。构建期就把话说死：泛型、解构、rest、默认值、取消的写法、没登记的类参数——六条禁令逐条拒绝，报错原文就是屏幕上的字（另有「查找参数不许可选」一条，见 `analyzer.ts:1180`，屏上不占位置）。
  3. **复杂对象靠 wire identity 过界**。Host 方法签名收 `Agent` 活对象，Client 那一侧拿到的形参是 `agentId: SessionId`。中间靠 `TypertLookupMap`——全仓库只有 3 个键：`agent`、`session`、`workspaceFileScope`。名字怎么变也在数据里：登记时写 `wire: 'workspaceFileScopeId'`，Client 的形参就叫 `workspaceFileScopeId`。
  4. **失败面收敛成一个类 + 一张码表**。全仓库 109 个码、22 个域；光 `gateway/` 一个域就 24 个。折叠规则只有一处：认得出的业务错误原样透传，认不出的折成 `gateway/internal`。Client 只判一个 `code`，不判 `instanceof`——跨 bundle 没有可靠的类身份。
- 术语预算（≤3 个新词）：**契约**、**码表**、**wire identity**（口播说「线上的身份」）。
  其余一律说人话——「program」说「一份程序」，「装饰器」说「标记」，「描述符」说「调用单」。
- 不做什么（防止跑偏）：
  - 不重讲事件三域（EP08）、effect 生命周期（EP09）、编排五层（EP10）、token 流（EP11）、沙箱（EP12）、日志与持久化（EP13）
  - 不把 `@RemoteScope` 当第二条正道：`packages/*/*/src` 里它**一处都没有**（28 处命中全在测试与 fixture）。策划案原写「`@Remote` / `@RemoteScope` 两条」，按代码改正
  - 不讲浏览器那一半怎么长——那是下一集（EP15）。这一集到「契约对齐、调用打通、失败有名字」为止
  - 不把 `gateway/internal` 说成「兜底万能码」：它是**认不出**的时候才折，认得出的一律原样透传
  - 不宣称这套契约能防篡改或做访问控制：它管的是**形状**，不是权限。权限在 `ctx.remoteAccess.decide()`，本集只提一句
- 现场演示（收据在 `demo/receipts-s2/E08-remote/`，重跑方式见该目录 README）：
  1. **真调一个 Remote 端点**：`fileReferences/list`，Host 签名收 `Agent`，我们只发 `agentId`——拿回一个非空数组。这一发就同时证明了「端点在」「lookup 在跑」「wire identity 生效」三件事
  2. **故意触发带域码的失败**：同一个端点，`agentId` 换成全零 UUID → `session/not-found`；再对 `session/state` 少给/多给/给错类型，依次拿到 `gateway/arguments-invalid`、`gateway/arguments-invalid`、`gateway/input-invalid`。**五种错法、三个码（有两对撞在同一个码上），全在一个信封里**
  3. **不是 Remote 的东西不冒充 Remote**：`POST /api/session/nosuch` 直接 HTTP 404 纯文本，连信封都不给
  4. **流走另一个通道**：同一个 `/api` 前缀上，`/api/remote.mux` 升级成 WebSocket（101）；不带 cookie 一样 401
- 钩子：wire 的另一头，浏览器那一半自己怎么长？→ Web 客户端（EP15）
- 验收：`make verify` 全绿 · 抽帧复看 · `make listen` 复听清单逐条过

## 为什么需要这一集

前面六集都在讲 Host 内部的事：谁在跑、跑到哪、什么时候能被杀。
这一集第一次跨出去——**问的是「跨出去」这件事本身凭什么成立。**

观众直觉里，「前端调后端」就是发个请求、后端查个数据库、返回 JSON。代码里的形状不是这样：
两边**不是同一个程序**，连类型系统都是分开的两套；调用能成立，是因为构建期生成了一份
两边都认的契约，运行期逐字段校验。这一集要把三个反直觉的差别讲清楚：

- 为什么根 solution 要**故意空着**，而不是「一个大 program 编译两遍」？
- 为什么参数表要禁掉泛型、解构、默认值、rest 这些最常用的写法？
- 为什么失败要收敛成一个类，而不是每层自己抛自己的错？

## 与策划案的出入

- 策划案写「`@Remote` / `@RemoteScope` 两条正道」。核对代码：`packages/*/*/src` 里 `@RemoteScope`
  **零处**，28 处命中全在 `packages/typert/*/tests/` 与 fixture。旁白改成「`@Remote` 是唯一入口」，
  `@RemoteScope` 只作为「另一条入口，本季的代码里没用上」一句带过，不做画面。
- 策划案写「参数表禁泛型/可选/解构/默认值/rest」。核对代码：**可选参数不是禁止的**——
  `signal?: AbortSignal` 在生成物里到处都是（那是取消参数，本来就可选）；被禁的是
  **lookup 参数**可选（`lookup parameter for agent cannot be optional`，`analyzer.ts:1180`）。
  旁白改成「查找参数不许可选」，不笼统说「可选参数不许」。
- 策划案写「码表 `<域>/<理由>`」。核对代码：形态对，但**数量要重算**。我原本打算说「21 个网关码」，
  实际是 **24** 个以 `gateway/` 开头的码（21 个基础设施码 + 3 个载体码，其中 `gateway/bad-request`
  两处都声明、只算一次）；全仓库共 **109** 个码、**22** 个域。
- 策划案写「复杂对象过 wire 靠 wire identity 与 `TypertLookupMap`」。核对代码：`TypertLookupMap`
  **不是 2 个键，是 3 个**（`agent`、`session`、`workspaceFileScope`）。原稿漏了第三个，
  而第三个恰好是演「Host 参数名 → wire 字段名 → Client 形参名」变化最清楚的那个。
- 策划案给的现场演示是「真调一个 Remote 端点（`cordis_inspect` 本身就是）」。核对：`cordis_inspect`
  是本会话的一个工具，不是 `/api` 上的 Remote 端点——它走的是另一条路。改成真调 `fileReferences/list`，
  因为它的 Host 签名里正好有一个 lookup 参数，一发就能把 wire identity 演出来。
- 文档与代码的一处漂移（本集亲测）：`docs/api-gateway.md:126` 说一元调用映射成
  `POST /api/<ns>/<method>`，实测确认如此；但同一份文档没有写「5 个包只有 `lib/` 没有 `src/`」这件事，
  而这正是「不重建就漂移」的活证据。收据里记了这 4 个包和它们贡献的 15 个孤儿端点。
