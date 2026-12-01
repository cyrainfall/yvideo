# CONTENT — ep14《两个程序的世界》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再动 HTML 版式。
> 反过来做（先写 HTML 再回头想内容）是这一集最贵的返工：改一句话要重排版式、重设锚点，
> 配完音还要重配、重算时间轴、重分字幕。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`
>
> 本集的取舍：**`文件:行` 只用在「屏上那行字正好是仓库某行的开头」的地方**（比如 `interface TypertLookupMap {`）。
> 生成器那六句报错原文是字符串字面量，仓库里那一行以 `this.fail(...)` 开头——
> 所以它们挂 `采集:demo/receipts-s2/E08-remote/sources.txt`，由 `sources.sh rules` 逐句抠出来。
> 这不是绕路：屏幕上演的是「生成器会打出来的话」，出处就该是**打出来的那句话本身**。

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.14 · 第二季 | 固定 |
| c-03 | 要点 | HOST / CLIENT | 自有:封面英文母题，正片不出现这两个词，只作视觉母题 |
| c-04 | 标题 | 两个程序的世界 | 文案 |
| c-05 | 副标 | 中间只隔一份*契约* | 文案 |
| c-06 | 代码 | "files": [] | 文件:tsconfig.json:10 |
| c-07 | 代码 | interface TypertLookupMap { | 文件:packages/core/agent/src/types.ts:29 |
| c-08 | 代码 | agent: TypertLookup<Agent, SessionId> | 文件:packages/core/agent/src/types.ts:30 |
| c-09 | 代码 | session/not-found | 采集:demo/receipts-s2/E08-remote/capture.txt |
| c-10 | 代码 | gateway/arguments-invalid | 采集:demo/receipts-s2/E08-remote/capture.txt |
| c-11 | 代码 | gateway/input-invalid | 采集:demo/receipts-s2/E08-remote/capture.txt |
| c-12 | 标注 | S02E08 · 远程调用与网关 | 自有:期号与主题词的拼合，无外部事实 |

## F1 两个尺寸

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 两个尺寸 | 文案 |
| f01-02 | 数据 | 8541 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f01-03 | 标注 | 服务端那一份 | 文案 |
| f01-04 | 数据 | 3515 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f01-05 | 标注 | 浏览器那一份 | 文案 |
| f01-06 | 代码 | "files": [] | 文件:tsconfig.json:10 |
| f01-07 | 代码 | NEVER flatten this solution into a | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f01-08 | 标注 | tsconfig.json | 文案 |

## F2 一条正道

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 一条正道 | 文案 |
| f02-02 | 数据 | 264 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f02-03 | 标注 | 44 个包 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f02-04 | 标注 | 31 条流 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f02-05 | 标注 | 233 条一元 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f02-06 | 标注 | 源码 | 文案 |
| f02-07 | 标注 | 生成物 | 文案 |
| f02-08 | 代码 | export function Remote< | 文件:packages/typert/protocol/src/index.ts:282 |
| f02-09 | 代码 | 'fileReferences/list': (agentId: SessionId | 文件:packages/api/session-controller/lib/typert.remote-client.d.ts:47 |
| f02-10 | 标注 | 流 | 文案 |
| f02-11 | 标注 | 一问一答 | 文案 |

## F3 打包时就拦下

六句报错原文都挂同一份收据——它们是「生成器会打出来的话」，`sources.sh rules` 逐句从
`packages/typert/generator/src/analyzer.ts` 抠出，连行号一起落进 `sources.txt`。

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 打包时就拦下 | 文案 |
| f03-02 | 代码 | generic Remote methods are not supported | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-03 | 代码 | Remote parameters must use identifier bindings | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-04 | 代码 | Remote parameters cannot be rest parameters | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-05 | 代码 | Remote parameters cannot have default values | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-06 | 代码 | Remote cancellation must use a parameter named signal | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-07 | 代码 | non-JSON class parameter Agent requires a TypertLookupMap entry | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f03-08 | 标注 | 打包的时候，不是调用的时候 | 文案 |

## F4 名字怎么变

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 名字怎么变 | 文案 |
| f04-02 | 代码 | list( | 文件:packages/api/session-controller/src/file-references.ts:33 |
| f04-03 | 代码 | agent: Agent, | 文件:packages/api/session-controller/src/file-references.ts:34 |
| f04-04 | 代码 | 'fileReferences/list': (agentId: SessionId, query: string, signal?: AbortSignal) | 文件:packages/api/session-controller/lib/typert.remote-client.d.ts:47 |
| f04-05 | 代码 | interface TypertLookupMap { | 文件:packages/core/agent/src/types.ts:29 |
| f04-06 | 代码 | agent: TypertLookup<Agent, SessionId> | 文件:packages/core/agent/src/types.ts:30 |
| f04-07 | 代码 | session: TypertLookup<Session, SessionId> | 文件:packages/core/session/src/index.ts:99 |
| f04-08 | 代码 | workspaceFileScope: TypertLookup<WorkspaceFileScope, SessionId> | 文件:packages/api/workspace-files/src/index.ts:95 |
| f04-09 | 代码 | wire: 'workspaceFileScopeId', | 文件:packages/api/workspace-files/src/index.ts:244 |
| f04-10 | 标注 | 服务端 | 文案 |
| f04-11 | 标注 | 浏览器 | 文案 |

## F5 跨过去

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 跨过去 | 文案 |
| f05-02 | 代码 | POST /api/fileReferences/list | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f05-03 | 标注 | lookup agent | 文案 |
| f05-04 | 标注 | resolve | 文案 |
| f05-05 | 标注 | fileReferences.list | 文案 |
| f05-06 | 代码 | 200 ok | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f05-07 | 代码 | session/not-found | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f05-08 | 代码 | 200 ok | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f05-09 | 标注 | 浏览器 | 文案 |
| f05-10 | 标注 | 服务端 | 文案 |

## F6 失败只有一个形状

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 失败只有一个形状 | 文案 |
| f06-02 | 代码 | gateway/arguments-invalid | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f06-03 | 代码 | gateway/input-invalid | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f06-04 | 代码 | gateway/bad-request | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f06-05 | 数据 | 109 个码 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f06-06 | 标注 | 22 个前缀 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f06-07 | 标注 | gateway 占 24 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f06-08 | 判据 | 五个错法，三个码 | 文案 |

## F7 不冒充

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 不冒充 | 文案 |
| f07-02 | 代码 | POST /api/session/nosuch | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f07-03 | 代码 | 404 | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f07-04 | 代码 | not found | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f07-05 | 代码 | GET /api/remote.mux | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f07-06 | 代码 | 101 | 采集:demo/receipts-s2/E08-remote/capture.txt |
| f07-07 | 标注 | WebSocket | 文案 |
| f07-08 | 判据 | 不是远程调用的东西，不冒充远程调用 | 文案 |

## F8 改约定，按顺序

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 改约定，按顺序 | 文案 |
| f08-02 | 标注 | source-only Host 分析 | 文案 |
| f08-03 | 标注 | Host 编译 | 文案 |
| f08-04 | 标注 | Client 编译 | 文案 |
| f08-05 | 标注 | Web 构建 | 文案 |
| f08-06 | 代码 | pnpm run build:lib | 文件:docs/api-gateway.md:157 |
| f08-07 | 数据 | 4 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f08-08 | 数据 | 15 | 采集:demo/receipts-s2/E08-remote/sources.txt |
| f08-09 | 标注 | EP15 | 固定 |
| f08-10 | 判据 | 浏览器那一半自己怎么长 | 文案 |
