# 拆开 DSH · 第二季 系列大纲

> 十二集，每集 3:00–4:30（硬顶 5:00）。第一季看机器怎么转；这一季下到深水区，看每个承重结构为什么长成这样。
> 每集只回答一个问题；屏幕上每个名字、数字、行号以仓库当前版本为准（`/Users/cyx/repo/deepseek-harness`，本季基线 HEAD `d98f5d6851` / DSH `0.2.3-alpha.1`）。
> 策划案与取舍依据见 `SERIES-S2-PLAN.md`；本文件只承接已开工集的滚动更新。

## EP07 接缝：两百个插件，为什么没长成意大利面 ✅

**问题**：一个「一切皆插件」的仓库，凭什么插件越多越有序？
**答案链**：插件多 ≠ 随便挂，一个能力要三角色齐全——定义（抽象类拥有 `ctx.<key>`，一个上下文一个名额）+ 提供方（`bash-local` / `bash-sandbox`，后者继承前者再换执行世界）+ 消费方（`tool-bash` 只认键，定义包只在 peer，提供方不在运行期依赖里）→ 五种注册形态发布时就得选对（命名注册表 `ctx.llm` / 单槽 `ctx.browserUse` / 有序尝试 认证链 / 每上下文一实例 `ctx.shell` / 注册即绑定 `ctx.credentials`）→ 判据：缺席分两种，硬 `inject` 缺席停 PENDING，可选 `ctx.get` 缺席才 `unavailable`；重复加载抛错是 cordis 的标准行为，不是包的守卫。
**现场演示**：`cordis_inspect` 取运行中的 `shell` 合约（`access` 双通道 + "loading a second throws"）→ `Config.listConfigs` 取插件行（本机 `bash-sandbox` 在列、`tool-bash` 为 `inactive`）→ 回源码钉死装配。收据在 `demo/receipts-s2/E01-inspect/`。
**证据**：`packages/shell/shell/src/index.ts:30-32,64-66`；`packages/shell/bash-local/src/index.ts:97-98`；`packages/shell/bash-sandbox/src/index.ts:45-46`；`packages/shell/tool-bash/src/index.ts:36,251,320` + `package.json:36,49-51,60`；`packages/llm/llm/src/index.ts:336-337,383,425`；`packages/browser-use/browser-use/src/index.ts:16,35-38`；`packages/client/connection/src/authentication.ts:44-55`；`packages/credentials/credentials/src/index.ts:205-214`；`vendor/cordis/src/reflect.ts:326`；`docs/capability-seams.md:709-829`（生成文件）。
**成片**：`renders/ep07-接缝.mp4`（4:25.2，两轮英文读法修正后重渲）· 工作区归档 `episodes/ep07/`（含 `NOTE.md` 与 `voice/读法规则.md`）· 封面 `publish/ep07/cover.png`。
**发布**：`BV1vj1tzNENa`（2026-11-28 00:05 投稿 · aid 117689251070826）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/ep07/result.json`。
**留的钩子**：消费方不 import 提供方，那插件之间怎么「听见」彼此？→ 事件。

## EP07.1 名字的三副面孔（补丁集）✅

> 不是新一集主线内容：EP07 播完后"一个能力、三个位置"里的**位置**没有定义，本片只补这一处。
> 对外可叫 EP07.1，内部工程 `projects/ep07.1-名字的三副面孔/`，**不单独占交付表新行**。

**问题**：EP07 说的"位置"，到底是什么？
**答案链**：**位置就是名字**，名字有三次存在——编译期是类型成员（`declare module` 声明合并，编译后整块擦除，所以定义必须是类：`interface` 编译后不存在，位置就没人站）→ 装配期是表里一格（`super(ctx,'shell')` 占位；第二个实现抛错，而抛错在 `vendor/cordis/src/reflect.ts:326`，不在 shell 包）→ 使用期是一次询问（`ctx` 是 Proxy，读属性即查 inject；`ctx.get` 是另一条路，不看声明）→ 精化：不是"一个上下文一格"，是**一个隔离作用域一格**（`context.ts:126-130`）。
**现场演示**（一次终端会话、两段收据）：`grep` 产物证明 `interface Context` 在 `lib/index.js` 出现 0 次、在 `lib/types/index.d.ts:14` 还在；`probe/position-probe.ts` 四行输出——占位抛错 / 未声明即抛 / `ctx.get` 拿到 / 两个隔离作用域各有一份。收据 `demo/receipts-s2/E07-1-position/`。
**证据**：`packages/shell/shell/src/index.ts:30-34,64-67,84,93`；`lib/index.js:83`；`lib/types/index.d.ts:14`；`vendor/cordis/src/service.ts:45-62`、`reflect.ts:176-212,269-279,326`、`context.ts:76,126-130`、`fiber.ts:172-179`；`packages/shell/tool-bash/src/index.ts:36,592`；`scripts/cordis-walk.ts:63-78`。
**成片**：`projects/ep07.1-名字的三副面孔/renders/ep07.1.mp4`（2:47.4）· 验收包 `renders/ep07.1-review/` · 读法 `voice/读法规则.md`。
**发布**：2026-11-29 11:20 · [BV1sh15z7Ee8](https://www.bilibili.com/video/BV1sh15z7Ee8) · 回执 `publish/result.json` · 封面 `publish/cover.png`（v2）。
**留的钩子**：与 EP07 同一个钩子——插件不互相引用，怎么「听见」彼此？→ 事件（EP08）。

## EP08 事件的三张地图：插件之间怎么说话 ✅

**问题**：几十个插件协作，为什么没有 import 地狱？
**答案链**：事件分三域（`session/event` 持久事实 / `agent/*` 实时协调 / `fs/*`、`tools/*` 能力策略）→ 分发模式是公开契约（`emit` / `waterfall` 必须 `next()` / `serial` 首个非空截断 / `parallel` 扇出 / `bail` 授权短路）→ `bail` 全库只有一处（`webserver/authorize`）→ 观察型 waterfall 监听器不调 `next()` 是静默否决。
**证据**：ch06、ch18、ch23、`cheatsheet.md` 分发模式表；已回仓库核 file:line，逐条落在 `projects/ep08-事件/FACTS.md`。矩阵实测：已声明事件 100 条（emit 66 / waterfall 22 / parallel 9 / serial 2 / bail 1），`session/event` 挂 37 个监听者。
**成片**：`projects/ep08-事件/renders/ep08.mp4`（3:43.5，10 帧 / 51 句）· 工作区归档 `projects/dsh-anatomy/episodes/ep08/`（含 `NOTE.md`）· 封面 `publish/ep08/cover.png`。
**发布**：`BV1mC1VzJEBt`（2026-11-29 13:30 投稿 · aid 117698075822966）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/ep08/result.json`。
**留的钩子**：事件挂上了，插件挂错了会怎样？→ 生命周期（EP09）。

## EP09 可逆的世界：热重载凭什么不漏 ✅

**问题**：改一条配置就重挂载，凭什么不多出一份回调？
**答案链**：一切注册都是 effect（连 `ctx.on` 都是，`events.ts:269`）、带回 disposer、逆序回卷（`fiber.ts:459`）；异步归还单并发，顺序依赖并进同一张单 → `inject` 缺失静默停 PENDING（`dsh-tools` 自己 inject `systemPrompt`，缺一个下游全停）→ Config 双面人（interface + schema，普通对象不行）与三态（`rawConfig` 原文 / `effectiveConfig` 卸载后仍可读、判活看 state / `resolveConfig` 试算不落账）→ `.volatile()` 换电池不停机，读值只在本操作内有效 → HMR = 删旧插件 → 等归还单兑现完 → 装新代码，失败回滚（`hmr/src/index.ts:711-719`）。
**证据**：`projects/ep09-生命周期/FACTS.md`（已回仓库核 file:line，含 HMR 行号勘误 711/712）；ch16/ch19/ch22/ch24 索引。
**现场演示**：`demo/receipts-s2/E03-lifecycle/leak-probe.txt`——同一插件两种写法各重挂三轮：裸 timer 采样 1 → 2 → 3（旧实例全活），effect 版 1 → 1 → 1；缺依赖的 `fiber state: PENDING` 全程无报错。
**成片**：`projects/ep09-生命周期/renders/ep09.mp4`（4:06.1，10 帧 / 55 句）· 工作区归档 `episodes/ep09/`（含 `NOTE.md`）· 封面 `publish/cover.png`（鲸鱼娘，母题「插件与装配」）。
**发布**：`BV1xa1jzsEzk`（2026-11-29 15:05 投稿 · aid 117698444921634）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`。
**新增闸门**：`make narrate` 前置 `script-gate`（§7.3 脚本定稿人签）——本集首发跳过了人审，纠正记录见 `doc/corrections.md` 2026-11-29。
**留的钩子**：语法讲完了。现在把镜头转向干活的——一个 agent 怎么变成一队 agent。→ 编排栈（EP10）。

## EP10 一台机器的五个刻度：多智能体怎么编 ✅

**问题**：委派、团队、计划、目标、待办——是五个功能，还是一台机器？
**答案链**：一条栈——委派决定谁执行、团队决定多执行者怎么共享、计划约束当前轮、目标约束跨轮，待办是贯穿全栈的最小账本 → 五者同一形状：日志事件（真相）→ 投影（读模型）→ 步骤边界（准入）→ 五档硬度：委派（身份 + 容量）、团队（`revision` CAS + 无环 DAG）、目标（`GoalRef` 修订号 + 轮次预算）是硬的；计划只有一行 `plan/mode` 日志，硬限制在沙箱与审批；待办整表替换、last-write-wins → 委派路由看方法在不在（`prepareContinuable` / `start`）；子级失败是 `stopReason` 不是异常；团队 CAS 不用锁；`blocked` 是唯一「因问题停下」的持久状态。
**证据**：`projects/ep10-五个刻度/FACTS.md`（五层 file:line 已回仓库核，含子代理 fact-check 的 6 处行号修正）；ch29 索引。
**现场**：本机 437 份会话日志（264 份子代理会话）事件普查——`subagent/descriptor` 264、`subagent/catalog` 278、`todo/write` 99、`team/task` 33、`goal/change` 30、`plan/mode` **0**；`goal/activation-changed` **0**（`ctx.emit` 不落盘）。做片时真开两个子代理，`list_agents` 两次快照里后一个从 `running` 变 `inactive`。收据 `demo/receipts-s2/E04-orchestration/`。
**成片**：`projects/ep10-五个刻度/renders/ep10.mp4`（3:27.8，10 帧 / 58 句）· 工作区归档 `episodes/ep10/`（含 `NOTE.md`）· 封面 `publish/cover.png`（鲸鱼娘，母题「并发与调度」，底图镜像 + 围裙印花补绘）。
**发布**：`BV1cA1jzLEGi`（2026-11-29 16:07 投稿 · aid 117698696642908）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`。
**与策划案的出入**：① `plan/mode`「永不进 transcript」更精确的表述是「状态只进日志；切换动作会注入一条用户通知」；② 策划案说「收 goal/团队事件收据」，实际收据是全机日志普查（含历史会话），计划层本机 0 次、如实写进旁白，不补造。
**留的钩子**：一队 agent 各说各话——流回来的字节长什么样？→ 流式与计量（EP11）。

## EP11 token 的河道：一次回复在代码里是什么形状 ✅

**工程**：`projects/ep11-token的河道/`（2026-11-29 开工；SCRIPT 已人签，成片已渲、已发布）。

**问题**：模型吐出的那条「河」，代码里怎么接、怎么数、怎么重放？
**答案链**：封闭七变体 `StreamChunk` → 四件套事实 → `expandAssistantStream()` 必须可逆 → 适配器三件事 → `TokenMeasurement` 是可重放快照 → `TokenUsage` 互不重叠 → `projectedTokens` 只是显示值。
**现场**：本机 443 份会话日志（380 份有模型流）全部展开：40336 条带流事件 → 15694583 个分片；`reasoning-delta` 61.76% / `tool-call-delta` 34.23% / `text-delta` 2.53%，四种事实合计不到 1.5%。收据 `demo/receipts-s2/E05-stream/chunk-census.txt`。
**成片**：`projects/ep11-token的河道/renders/ep11.mp4`（3:52.87，11 帧 / 55 句）· 系列副本 `renders/ep11-token的河道.mp4` · 归档 `episodes/ep11/` · 验收包 `renders/ep11-review/` · 封面 `publish/ep11/cover.png`（鲸鱼娘，母题「事件与流」）。
**发布**：`BV1aS1yz2EoG`（2026-11-29 19:52 投稿 · 19:57 开放浏览 · aid 117699585837341 · 平台时长 233s）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`。

## EP12 执行世界：read-only 模式下的 rm -rf ✅

**工程**：`projects/ep12-执行世界/`（2026-11-29 开工并完成：SCRIPT 人审授权后配音，屏上内容授权确认，render + review 已完成并发布）。现场收据 `demo/receipts-s2/E06-sandbox/seatbelt-deny.txt`。

**问题**：受限模式里一条危险命令跑出去，到底发生什么？
**答案链**：沙箱是 argv 包装器不建进程 → `SandboxMode` 只管文件效果 → 归因三步 → 拒绝签名是后端方言（bwrap EROFS / Landlock EACCES / Seatbelt EPERM）→ `enforcement: 'partial'` 是事实 → 会话 cwd 即边界 → SSH 换的是整个执行世界。
**成片**：`projects/ep12-执行世界/renders/ep12.mp4`（3:32.48，12 帧 / 57 句）· 验收包 `renders/ep12-review/` · 封面 `renders/ep12-cover.png`（鲸鱼娘插画底图，母题「工具与权限」）。
**发布**：`BV1rh1yzfEaQ`（2026-11-29 21:53 投稿 · aid 117700055599451）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/ep12/result.json`。

## EP13 不会撒谎的日志：熬过崩溃与版本更迭 ✅

**工程**：`projects/ep13-日志/`（2026-11-29 开工并完成：脚本人工确认后配音，9 帧 / 66 句 / 1038 字）。现场收据 `demo/receipts-s2/E07-log/`（`capture.sh` 取本会话日志快照跑三种读法；`sources.sh` 按行号回仓库取每一行被引用的代码）。

**问题**：为什么敢说「模型可见即已记录」，还敢升级格式不丢老会话？
**答案链**：`append` resolve ≠ 持久化，flush 才是承诺（刷盘点全在不可逆动作前）→ 撕裂的尾巴可判、整段丢掉（砍 7 字节实验上屏）→ 崩溃留痕「有 start 没 end」，恢复追加不改写 → 已提交代际不可变、只新建不覆盖 → `SESSION_FORMAT_VERSION` 单一真源、相邻链缺一段就拒 → 迁移物理可复用、语义不复用 → `unknown-state` 与「改小版本号 ≠ 回滚」→ 水位只折叠同 session + 同 format version，允许重发禁止缺口。
**成片**：`projects/ep13-日志/renders/ep13.mp4`（4:18.72，9 帧 / 66 句 / 68 行字幕）· 验收包 `renders/ep13-review/` · 封面 `renders/ep13-cover.png`（鲸鱼娘插画底图，母题「会话与上下文」）。
**发布**：`BV1bw1mzjEdQ`（2026-11-29 23:42 投稿 · aid 117700491805541 · cid 44030821367）· 分区 科技/计算机技术 · 声明 含AI生成内容 · 标签 10 个 · 回执 `publish/ep13/result.json`。素材基线 DSH `0.2.3-alpha.1`（HEAD `d98f5d6851`）。

## EP14 两个程序的世界：Host 与 Client 隔空握手 ⬜

**问题**：一份真相在 Node 里，浏览器要用，中间隔着什么？
**答案链**：两个独立 `ts.Program` → `@Remote` 构建期生成严格契约 → 参数表禁泛型/可选/解构/默认/rest → wire identity → 失败面收敛成一个 `RemoteError` + 域码 → 流不伪装成 Remote → 改约定先 `build:lib` 先 Host 后 Client。

## EP15 浏览器那一半：屏幕上的像素归谁管 ⬜

**问题**：一个对话页面几十个包往里塞东西，凭什么不乱？
**答案链**：六层所有权（状态 / 位置 / 跨包行为 / 声明）→ `WebBootGraph` + `dsh.client` + `exports["./client"]` → `ctx.slots.inject` + `register`，同 dock 多提供方未配 id 抛 `WEB_PROVIDER_AMBIGUOUS` → HMR 跟随模块图 → 视觉纪律：整页审查单位、发丝线、圆角选档。

## EP16 模型的第三方器官：MCP、技能与 LSP ⬜

**问题**：第三方工具接进一棵有纪律的树，边界画在哪？
**答案链**：三元结构 + 分层注册表 + 闭合联合 → MCP 一服务器一连接、名字带前缀 → 动态插件三级身份（Plugin / Package / Run）→ 多模态五通道只登记名字 → 附件准入先于规范化 → 先持久化后追加事件 → 失败方向是关闭。

## EP17 会变红的守卫：AI 改的代码怎么测 ⬜

**问题**：一个 agent 大量参与开发的仓库，测试凭什么可信？
**答案链**：七层各答一问 → 只 mock 三类昂贵边界（LLM / 网络 / 时钟）→ e2e 验证外部世界，不做关键词探测 → 测试真实入口 `lib/bin.js` → 覆盖率按文件 100% 是门禁，未覆盖行优先删死代码 → 回归守卫必须先制造一次红 → CI 强制 `DSH_SNAPSHOT=replay`。

## EP18 一概念一个词：118 篇文档怎么不散架 ⬜

**问题**：40 个章节、99 条术语、上百个包——凭什么每一处说的是同一件事？
**答案链**：一概念一术语（`turn` / `step` / `Round` 不可互换）→ 一个事实一个家（tier 划归属层）→ 文档预算三级裁决 Relocate → Condense → Raise → rescope 只改名守不变量 → 评审堆叠回引入层 → 失败面 fail-closed → 收束：把 E01–E10 摆回一张图，打结回接缝。
