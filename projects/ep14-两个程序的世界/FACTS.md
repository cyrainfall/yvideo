# FACTS — ep14《两个程序的世界》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-30 的工作区读取；复核命令一律在 DSH 仓库根执行。
本机收据在 `demo/receipts-s2/E08-remote/`，重跑方式见该目录 `README.md` 与 `sources.sh`。

**本集最要紧的一条纪律**：屏幕上的每个数、每个码、每个标识符，都要能在一个 200 响应里、
或在一行源码里被指出来。文档会落后于代码——本集亲自抓到一处（见第九节），所以凡「文档这么说」
的句子一律降级为「代码这么说」才上屏。

## 表 A · 两个程序，不是一个大程序

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 根 solution 是**故意无程序**的：`files: []`，且注释写明「**永远不要**把这份 solution 摊平成单个 `ts.Program`（脚本只种 `tsconfig.host.json` 或 `tsconfig.client.json`）」 | `tsconfig.json:5-8` | `sed -n '5,8p' tsconfig.json` |
| Host 只是两个检查单元之一；Client 在 `tsconfig.client.json` 里单独检查。原因是**两侧把 cordis Context 合并在同一批 key 上，一个 program 看不见两边** | `tsconfig.host.json:2-4` | `sed -n '2,4p' tsconfig.host.json` |
| 生成器**只**用 Host aggregate 当唯一 `ts.Program` 种子；逐 face 建 program 时按 face 选 aggregate 路径 | `packages/typert/generator/src/analyzer.ts:374-384`、`:344-345` | `sed -n '374,384p' packages/typert/generator/src/analyzer.ts` |
| 工作区只声明一个 face：`['host']`。Client 那一侧不靠再分析一遍源码，而是**消费** Host 写下的声明 | `scripts/typert-faces.ts:5`、`docs/api-gateway.md:102` | `sed -n '5p' scripts/typert-faces.ts` |
| Host 程序的规模：`tsc -p tsconfig.host.json --listFilesOnly` 数出 **8541** 个文件；Client 侧 **3515** 个 | 采集（本机实测，2026-11-30） | `demo/receipts-s2/E08-remote/sources.sh` 的 `census` 段；见 `sources.txt` |
| 两侧规模差 ≈ 2.4 倍——Host 要看见 Node 那一半的全部依赖，Client 只看见浏览器能有的那些 | 采集（由上一条两个数相除） | 同上 |

## 表 B · 一条正道：`@Remote`

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| `@Remote` 的契约：标记**一个公开实例方法**为直接 Remote 调用；有三种形态（裸装饰器 / 带端点名 / 带 options） | `packages/typert/protocol/src/index.ts:278-296` | `sed -n '278,296p' packages/typert/protocol/src/index.ts` |
| 源码里的 `@Remote` 装饰器行：**264** 处，分布在 **44** 个包（只数 `packages/*/*/src`，排除 `typert/` 自身与测试） | 采集（本机实测） | `sources.sh` 的 `census` 段 C2 |
| 生成物里的端点：**264** 个（44 个包的 `lib/typert.remote-client.d.ts` 中 `TypertRemoteMap` 条目），其中**流 31 / 一元 233** | 采集（本机实测） | 同上 C3；两个 264 相等是这次特意核过的 |
| 流的写法有两种：裸 `{ mode: 'stream' }` 与带名字 `{ name: 'watch', mode: 'stream' }`，合计 **31** 处——与生成物里的 31 条流对得上 | 采集（本机实测） | `sources.sh` 的 `census` 段 C2 |
| 端点的写法定型：`'<命名空间>/<方法名>'`，例 `'fileReferences/list'` | `packages/api/session-controller/lib/typert.remote-client.d.ts:47` | `sed -n '47p' packages/api/session-controller/lib/typert.remote-client.d.ts` |
| `@RemoteScope` 在 `src` 里**一处都没有**（全仓库 28 处命中全在测试与 fixture；`src` 里那唯一一条是 `analyzer.ts:1443` 的**注释**）——所以本集不把它当主线索 | 采集（本机实测） | `sources.sh` 的 `census` 段 C4 |

## 表 C · 构建期就把话说死：参数表的六条禁令（另有一条不上屏）

生成器不是「尽力而为」，它在**生成期**拒绝不合规的签名，报错原文如下（这些字符串就是屏幕上的字）：

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 泛型方法直接拒：`generic Remote methods are not supported` | `packages/typert/generator/src/analyzer.ts:1144` | `sed -n '1144p' packages/typert/generator/src/analyzer.ts` |
| 参数必须是标识符绑定：`Remote parameters must use identifier bindings` | `packages/typert/generator/src/analyzer.ts:1157` | `sed -n '1157p' packages/typert/generator/src/analyzer.ts` |
| 不许 rest：`Remote parameters cannot be rest parameters` | `packages/typert/generator/src/analyzer.ts:1159` | `sed -n '1159p' packages/typert/generator/src/analyzer.ts` |
| 不许默认值：`Remote parameters cannot have default values` | `packages/typert/generator/src/analyzer.ts:1160` | `sed -n '1160p' packages/typert/generator/src/analyzer.ts` |
| 取消只能用 `signal` + 全局 `AbortSignal`，且必须是最后一个参数 | `packages/typert/generator/src/analyzer.ts:1163-1172` | `sed -n '1163,1172p' packages/typert/generator/src/analyzer.ts` |
| 非 JSON 的类参数必须登记进 `TypertLookupMap`：`non-JSON class parameter Agent requires a TypertLookupMap entry` | `packages/typert/generator/src/analyzer.ts:1198` | `sed -n '1198p' packages/typert/generator/src/analyzer.ts` |
| **查找参数**不许可选：`lookup parameter for agent cannot be optional`（这一条不上屏，但要记住：被禁的是 lookup 参数，不是所有可选参数——`signal?: AbortSignal` 在生成物里到处都是） | `packages/typert/generator/src/analyzer.ts:1180` | `sed -n '1180p' packages/typert/generator/src/analyzer.ts` |
| 每条禁令都有一个对应的测试（共 56 个用例，本次跑 45 passed / 11 skipped） | `packages/typert/generator/tests/remote-model.spec.ts:870-915` | `./node_modules/.bin/vitest run packages/typert/generator/tests/remote-model.spec.ts -t "rejects"` |

## 表 D · 复杂对象怎么过 wire：wire identity

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| Host 侧的签名收的是**活对象**：`list(agent: Agent, query: string, signal: AbortSignal)` | `packages/api/session-controller/src/file-references.ts:34-37` | `sed -n '34,37p' packages/api/session-controller/src/file-references.ts` |
| Client 侧拿到的是**同一个方法的另一个签名**：`(agentId: SessionId, query: string, signal?: AbortSignal)`——`Agent` 变成 `SessionId` | `packages/api/session-controller/lib/typert.remote-client.d.ts:47` | `sed -n '47p' packages/api/session-controller/lib/typert.remote-client.d.ts` |
| 描述符那一侧同样只留 `agentId` 与 `query` 两个字段 | `packages/api/session-controller/lib/typert.remote-client.d.ts:86` | `sed -n '86p' packages/api/session-controller/lib/typert.remote-client.d.ts` |
| 全仓库 `TypertLookupMap` 一共**三个**键：`agent`（`TypertLookup<Agent, SessionId>`）、`session`（`TypertLookup<Session, SessionId>`）、`workspaceFileScope`（`TypertLookup<WorkspaceFileScope, SessionId>`） | `packages/core/agent/src/types.ts:28-36`、`packages/core/session/src/index.ts:97-101`、`packages/api/workspace-files/src/index.ts:92-97` | `sed -n '92,97p' packages/api/workspace-files/src/index.ts` |
| 这张表默认是空的——协议层只留 `export interface TypertLookupMap {}`，由各个 owner 包 merge 进自己的键 | `packages/typert/protocol/src/types.ts:38-41` | `sed -n '38,41p' packages/typert/protocol/src/types.ts` |
| 一个 lookup 登记的五个字段：`parameter`（Host 参数名）、`wire`（线上字段名）、`resource`、`hostTypeSymbol`、`wireTypeSymbol`，加一个 `resolve` | `packages/api/workspace-files/src/index.ts:242-249` | `sed -n '242,249p' packages/api/workspace-files/src/index.ts` |
| 现场可见的名字替换：Host 参数叫 `workspaceFileScope`，Client 拿到的形参叫 `workspaceFileScopeId`——**`wire` 字段名就是 Client 的形参名** | `packages/api/workspace-files/lib/typert.remote-client.d.ts:15` | `sed -n '15p' packages/api/workspace-files/lib/typert.remote-client.d.ts` |
| 查找提供者有两个动词：`register()` 给稳定声明 + 默认解析器；`configure()` 给 Host 组装方拥有的解析器（可异步、绑 effect 生命周期） | `packages/typert/protocol/src/types.ts:789-810` | `sed -n '789,810p' packages/typert/protocol/src/types.ts` |
| 现场实测：Host 签名收 `Agent`，Client 发 `agentId`，真调成功并拿回一个非空数组（**长度随那条会话的工作目录而变**，所以收据里记的是「实测拿回数组」，不写死条数） | 采集（本机实测） | `demo/receipts-s2/E08-remote/capture.txt` 第 2 节 |
| 现场实测：把 `agentId` 换成全零 UUID，返回的是业务码 `session/not-found`（不是传输错误）——**解析失败发生在业务侧，走的是同一个信封** | 采集（本机实测） | 同上 |

## 表 E · 失败面收敛成一个类 + 一张码表

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 只有一个失败类 `RemoteError`，继承 `HarnessError`；识别**永远按 `code`，绝不按 `instanceof`**（跨 realm / 跨 bundle） | `packages/typert/protocol/src/remote-error.ts:14-16` | `sed -n '14,16p' packages/typert/protocol/src/remote-error.ts` |
| 码的形态是 `<域>/<理由>`；协议层自己先声明三个**载体码**：`gateway/bad-request`、`gateway/cancelled`、`gateway/internal` | `packages/typert/protocol/src/types.ts:103-110` | `sed -n '103,110p' packages/typert/protocol/src/types.ts` |
| 全仓库声明的码共 **109** 个，分布在 **22** 个域：`agent-preset` `credential` `directory-picker` `document-render` `gateway` `job` `llm` `pairing` `plan` `plugin-manager` `plugin-market` `remote-access` `remote-connection` `schedule` `session` `session-status` `settings` `speech` `subagent` `terminal` `workspace` `workspace-file` | 采集（本机实测，扫全部 `RemoteErrorDetailsMap` 声明） | `sources.sh` 的 `census` 段 |
| 其中 `gateway` 一个域就占 **24** 个码（含 21 个网关基础设施码 + 3 个载体码） | `packages/api/gateway/src/remote-error-codes.ts:11-38` | `sed -n '11,38p' packages/api/gateway/src/remote-error-codes.ts` |
| 网关错误类的消息形态：`typert gateway: ${endpoint}: ${message}`——**端点名写在消息里**，所以一条错误自己说得清是哪个端点出的 | `packages/api/gateway/src/index.ts:184-213` | `sed -n '184,213p' packages/api/gateway/src/index.ts` |
| 折叠规则只有一处：`remoteErrorOf()` 认得出的业务错误**原样透传**（`code`/`message`/`details` 三样都不动）；认不出的一律折成 `gateway/internal`，`details: {}` | `packages/api/gateway/src/index.ts:1493-1506` | `sed -n '1493,1506p' packages/api/gateway/src/index.ts` |
| 会话控制器自己抛的业务码示例：`session/agent-busy`（理由是「这个子会话请走 subagent delivery」）、`session/not-found`、`session/writer-held` | `packages/api/session-controller/src/agent.ts:104-114`、`:186-212` | `sed -n '104,114p' packages/api/session-controller/src/agent.ts` |

## 表 F · 现场收据：五条失败，五个码

全部来自对运行中 Host 的真调用（`demo/receipts-s2/E08-remote/capture.txt`，可重跑）：

| 上屏断言 | 出处 | 复核方式 |
|---|---|---|
| 缺参数 → `gateway/arguments-invalid`，消息尾巴 `args fields do not match the descriptor: missing "request"` | 采集 | `capture.txt` 第 3 节 |
| 多参数 → 同一个码，消息换成 `unexpected "extra"` | 采集 | 同上 |
| 类型错 → 换成 `gateway/input-invalid`，`details` 里多一个 `field` 字段 | 采集 | 同上 |
| 端点与方法名不符 → `gateway/bad-request`，消息 `method "session/list" does not match endpoint "session/state"` | 采集 | 同上 |
| 信封本身不合法 → 也是 `gateway/bad-request`，消息 `invalid client-request message` | 采集 | 同上 |
| 不存在的端点 → **HTTP 404 纯文本** `not found`，连 RPC 信封都不给——不是 Remote 的东西不冒充 Remote | 采集 | `capture.txt` 第 4 节 |
| 没带 cookie 的裸调用 → HTTP **401** `unauthorized`，在进入网关之前就被挡 | 采集 | `capture.txt` 第 0 节 |

## 表 G · 流走另一个通道

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 所有 Remote 流共用一条 WebSocket 路由：`/api/remote.mux` | `packages/api/gateway/src/stream-protocol.ts:6-7` | `sed -n '6,7p' packages/api/gateway/src/stream-protocol.ts` |
| 一元调用走的却是 HTTP：Client 侧 `connection.rpc.call('/api', endpoint, { args }, signal)`，HTTP 载体映射成 `POST /api/<ns>/<method>` | `packages/api/gateway/src/client/index.ts:459`、`docs/api-gateway.md:126` | `sed -n '459p' packages/api/gateway/src/client/index.ts` |
| 现场实测：`/api/remote.mux` 带 cookie 升级 → **101**；不带 cookie → **401** | 采集 | `capture.txt` 第 5 节 |
| 边界是明写的：会话事件流、分页、增量 reduce、投影、实体子流**仍然需要另一套数据协议**，即使复用同一条 Connection，也**不许**伪装成 Remote 方法或进入调用描述符 | `docs/api-gateway.md:164` | `sed -n '164p' docs/api-gateway.md` |
| 这套「另一套协议」是真实存在的，不是纸上边界：Client 侧有 `RemoteJournalStream`（游标 + 分页 + 活尾）与 `RemoteSnapshotStream` | `packages/api/gateway/src/client/journal-stream.ts:1`、`packages/api/gateway/src/client/index.ts:39-49` | `sed -n '1p' packages/api/gateway/src/client/journal-stream.ts` |
| 转发事件的流端点是网关内部的逻辑端点 `$events`，不是普通 Remote 端点 | `packages/api/gateway/src/stream-protocol.ts:9-13` | `sed -n '9,13p' packages/api/gateway/src/stream-protocol.ts` |

## 表 H · 改约定必须按顺序重建

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 构建顺序是硬的：先跑 source-only 的 Host 分析（`scripts/generate-typert.ts`），再编译打包 Host 与 Client 两个 face，最后构建 Web | `docs/api-gateway.md:102` | `sed -n '102p' docs/api-gateway.md` |
| 生成物在包编译**之前**写出；Host 的 tsdown 只降级装饰器、不再生成元数据；Client 那一趟**消费**这些声明 | `docs/api-gateway.md:102` | 同上 |
| 生成物一共四个文件：`typert.host.js` / `typert.host.d.ts` / `typert.remote-client.js` / `typert.remote-client.d.ts`（另有一份 `.d.ts.map`），每个贡献包写进自己的 `lib/` | `docs/api-gateway.md:108-116` | `sed -n '108,116p' docs/api-gateway.md` |
| 客户端声明里的**参数名来自 wire 字段**，类型引用原包导出的 Client-safe 类型；`.d.ts.map` 把生成属性映射回 Host 里那个 `@Remote` 方法，所以编辑器能一跳跳回真实现 | `docs/api-gateway.md:118-120` | `sed -n '118,120p' docs/api-gateway.md` |
| 干净的工作区**不能跳过**这一步——只改方法体不用重建，但只要动了装饰器/导出名/命名空间/参数/返回值/lookup/Context/取消签名，就必须按序重建：Host 先出严格契约，Client 再编译打包 | `docs/api-gateway.md:154-160` | `sed -n '154,160p' docs/api-gateway.md` |
| 本集实测到「不重建就漂移」的真凭据：**4 个包**只有 `lib/` 没有 `src/`，它们的生成物还在、源码已不在仓库里——这 4 个包贡献了 **15** 个孤儿端点（279 − 264） | 采集（本机实测，`packages/api/account-controller/` 等） | `sources.sh` 的 `census` 段 C3 |
| 层序也是硬的：`remotes → gateway → connection → webserver`；BFF 与 Typert RPC 在 `packages/api`，Connection 与 WebServer 分别在 `packages/client/connection` 与 `packages/host/webserver` | `docs/api-gateway.md:166` | `sed -n '166p' docs/api-gateway.md` |

## 八、现场演示收据（已录，可重跑）

`demo/receipts-s2/E08-remote/`：

| 文件 | 是什么 |
|---|---|
| `README.md` | 怎么重跑、需要什么、看到什么算对 |
| `probe_remote.mjs` | 探针本体：只记结构（端点名/状态/`code`/`details` 的键名/数组长度），**不记任何正文** |
| `capture.txt` | 本次实跑输出（就是表 F、表 G 里那些行） |
| `sources.sh` | 把本表每条 `复核方式` 收成一条命令；`census` 段重算所有计数 |
| `sources.txt` | `sources.sh` 的输出，供 G11 回链 |

## 九、与策划案 / 知识库的出入（改稿依据）

| 出入 | 策划案/知识库怎么说 | 代码/实测怎么说 | 本集怎么处理 |
|---|---|---|---|
| **端点总数** | 策划案没给数，我一度想用「279 个端点」 | 生成物里确实有 279 条，但其中 **15** 条来自 **4** 个「只有 `lib/` 没有 `src/`」的包（11 + 2 + 1 + 1）；把范围收到有源码的包，是 **264**，正好等于源码里的装饰器数 | 屏上用 **264**，并注明「只数有源码的包」。两个数相等这件事本身就是个证据：**生成物和源码对得上** |
| **`TypertLookupMap` 的键数** | 我先写成「两个：`agent` 与 `session`」 | 还有第三个：`workspaceFileScope`（`packages/api/workspace-files/src/index.ts:92-97`），全仓库共 **3** 个键 | 屏上写 **3**，并举 `workspaceFileScope` → `workspaceFileScopeId` 这一对，因为它把「Host 参数名 → wire 字段名 → Client 形参名」的变化演得最清楚 |
| **`@RemoteScope`** | 策划案把它和 `@Remote` 并列成「两条正道」 | `packages/*/*/src` 里 `@RemoteScope` **0 处**，只在测试与 fixture 里 | 降级为一句带过，不做画面。改成「`@Remote` 是唯一入口」 |
| **「文档说的」vs「代码说的」** | 我原本打算按 `docs/api-gateway.md` 讲「网关只认两段式端点」 | 文档 `:164` 的边界句与代码一致，但文档 `:126` 说的 `POST /api/<ns>/<method>` 我**实测验证过**才用 | 凡文档句子，先在 Host 上打一发真调用；打不出来的就不上屏 |
| **`gateway/*` 的码数** | 先前草稿写「21 个」 | `remote-error-codes.ts` 里 21 个基础设施码，加上协议层的 3 个载体码（其中 `gateway/bad-request` 在两处都声明），合计**24** 个以 `gateway/` 开头的码 | 屏上写 **24**，画面只展示 `bad-request` / `input-invalid` / `arguments-invalid` 三个——因为这三个是实测抓到的 |
| **「一个 program」的说法** | 容易讲成「编译一次两边都看得见」 | 根 solution 的注释是**反向**的：`files: []`、永远不要摊平 | 这是本集的核心反转：**根 solution 永不作为种子**。写进第一帧 |
