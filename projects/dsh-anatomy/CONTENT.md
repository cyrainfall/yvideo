# CONTENT — 拆开 DSH · EP07《接缝》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 本文件由 `tools/content_bootstrap.py` 从现有 frame HTML 反向抽出，是**草稿**：
> 文字已与 HTML 对齐，出处一列需要人工确认（`?待填` 的地方 G11 会红）。
> 从此以后以本文件为准：改字先改这里，再让 HTML 跟上。
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.07 · 第二季 | 固定 |
| c-03 | 要点 | CAPABILITY SEAM / 插件架构 | 自有:封面英文母题，正文没有这串字 |
| c-04 | 标题 | 接缝 | 固定 |
| c-05 | 副标 | 两百个插件，为什么没长成*意大利面* | 文案 |
| c-06 | 代码 | capability seam | 自有:与 kicker 同源的英文母题 |
| c-07 | 代码 | ctx.shell | 文案 |
| c-08 | 代码 | dsh-shell | 文案 |
| c-09 | 代码 | dsh-bash-local | 文案 |
| c-10 | 代码 | dsh-bash-sandbox | 文案 |
| c-11 | 代码 | dsh-tool-bash | 文案 |
| c-12 | 标注 | S02E01 · 三角色：定义 / 提供方 / 消费方 | 自有:期号与三角色标签，全片模板件 |

## F1 两百个插件的秩序

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 两百个插件的秩序 | 文案 |
| f01-02 | 要点 | 插件越多，凭什么越有序？ | 文案 |
| f01-03 | 要点 | 它没有内核 | 文案 |
| f01-04 | 要点 | 一切只能靠插件 | 文案 |
| f01-05 | 代码 | Config.listConfigs | 文案 |
| f01-06 | 要点 | 248条配置条目（本机运行中） | 采集:demo/receipts-s2/E01-inspect/config-total.json |
| f01-07 | 要点 | 没有缠成一团意大利面 | 文案 |
| f01-08 | 要点 | 答案不在插件里，在插件之间。 | 文案 |
| f01-09 | 要点 | 可替换的接缝 | 文案 |
| f01-10 | 要点 | 121 个能力 · 64 core · 36 seam · 20 service · 1 bundle | 生成:docs/capability-seams.md |
| f01-11 | 要点 | docs/capability-seams.md:709-829 （生成文件 · scripts/gen-doc-graphs.ts） | 文件:docs/capability-seams.md:709-829 |

## F2 一个能力，三个位置

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 一个能力，三个位置 | 文案 |
| f02-02 | 要点 | 定义拥有 ctx.shell；两个实现接在线上；消费方只按 key 找它。 | 文案 |
| f02-03 | 标注 | 01Definition / 定义 | 固定 |
| f02-04 | 代码 | dsh-shell | 文案 |
| f02-05 | 要点 | ShellExecutor 拥有这个键 · 一个上下文一个名额 | 文案 |
| f02-06 | 代码 | ctx.shell | 文案 |
| f02-07 | 标注 | 02Provider / 提供方 | 固定 |
| f02-08 | 代码 | bash-local | 文案 |
| f02-09 | 要点 | 本地执行器 · extends ShellExecutor | 文案 |
| f02-10 | 代码 | bash-sandbox | 文案 |
| f02-11 | 要点 | 沙箱执行器 | 文案 |
| f02-12 | 代码 | extends LocalBashExecutor | 文案 |
| f02-13 | 标注 | 03Consumer / 消费方 | 固定 |
| f02-14 | 代码 | tool-bash | 文案 |
| f02-15 | 要点 | 注入 ctx.shell · 向模型暴露 bash | 文案 |
| f02-16 | 要点 | tool-pwsh · Windows 上的同一 seam | 文案 |
| f02-17 | 代码 | no import | 文案 |
| f02-18 | 引用 | packages/shell/shell/src/index.ts:64 · packages/shell/tool-bash/src/index.ts:36 | 文件:packages/shell/shell/src/index.ts:64;packages/shell/tool-bash/src/index.ts:36 |

## F3 定义是类，不是一个名字

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 定义是类，不是一个名字 | 文案 |
| f03-02 | 要点 | Service Definition（服务定义）有两半：一半把键写进 Context，一半是抽象类。 | 文案 |
| f03-03 | 引用 | packages/shell/shell/src/index.ts:30-32,64-66 | 文件:packages/shell/shell/src/index.ts:30-32,64-66 |
| f03-04 | 要点 | ① 类型面 — 把 shell 写进 Context | 文案 |
| f03-05 | 代码 | 30declare module '@deepseek-ai/cordis' { | 文件:packages/shell/shell/src/index.ts:30 |
| f03-06 | 代码 | 31 interface Context { | 文件:packages/shell/shell/src/index.ts:31 |
| f03-07 | 代码 | 32 shell: ShellExecutor | 文件:packages/shell/shell/src/index.ts:32 |
| f03-08 | 要点 | ② 另一半 — 抽象类；键在构造里交出去 | 文案 |
| f03-09 | 代码 | 64export abstract class ShellExecutor extends Service { | 文件:packages/shell/shell/src/index.ts:64 |
| f03-10 | 代码 | 65 constructor(ctx: Context) { | 文件:packages/shell/shell/src/index.ts:65 |
| f03-11 | 代码 | 66 super(ctx, 'shell') | 文件:packages/shell/shell/src/index.ts:66 |
| f03-12 | 要点 | 键在这里交出去 | 文案 |
| f03-13 | 要点 | 一个位置 | 文案 |
| f03-14 | 代码 | ShellExecutor | 文案 |
| f03-15 | 标注 | 1 / 1 | 固定 |
| f03-16 | 要点 | 一个上下文，这个位置只容一个实现 | 文案 |
| f03-17 | 要点 | 第二个实现 | 文案 |
| f03-18 | 代码 | service "shell" has been | 文案 |
| f03-19 | 代码 | registered at <…> | 文案 |
| f03-20 | 要点 | 不是 shell 包的守卫 · 是 cordis 的规矩：一个服务名一个位 | 文案 |
| f03-21 | 引用 | vendor/cordis/src/reflect.ts:326 | vendor/cordis/src/reflect.ts:326 |

## F4 提供方是继承，不是重写

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 提供方是继承，不是重写 | 文案 |
| f04-02 | 代码 | ShellExecutorabstract · dsh-shell | 文案 |
| f04-03 | 代码 | extends | 文案 |
| f04-04 | 代码 | LocalBashExecutor | 文案 |
| f04-05 | 代码 | @deepseek-ai/dsh-bash-local | 文案 |
| f04-06 | 代码 | extends | 文案 |
| f04-07 | 代码 | SandboxBashExecutor | 文案 |
| f04-08 | 代码 | @deepseek-ai/dsh-bash-sandbox | 文案 |
| f04-09 | 要点 | 不是从抽象类重写一遍 | 文案 |
| f04-10 | 代码 | static inject | 文案 |
| f04-11 | 要点 | 只这一个 | 文案 |
| f04-12 | 代码 | override | 文案 |
| f04-13 | 代码 | ['subprocess'] | 文案 |
| f04-14 | 代码 | ['subprocess', 'sandbox', 'sandboxPolicy'] | 文案 |
| f04-15 | 要点 | 改的是执行世界，不是工具契约。 | 文案 |
| f04-16 | 要点 | 换提供方，连带换的是依赖面；消费方一个字不用改。 | 文案 |
| f04-17 | 引用 | packages/shell/bash-local/src/index.ts:97-98 · packages/shell/bash-sandbox/src/index.ts:45-46 | 文件:packages/shell/bash-local/src/index.ts:97-98;packages/shell/bash-sandbox/src/index.ts:45-46 |

## F5 消费方只认 key

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 消费方只认 key | 文案 |
| f05-02 | 代码 | tool-bash/src/index.ts | 文案 |
| f05-03 | 代码 | tool-bash/package.json | 文案 |
| f05-04 | 标注 | 251 | 固定 |
| f05-05 | 代码 | const defaultMode = ctx.shell.sandboxMode | 文案 |
| f05-06 | 标注 | 320 | 固定 |
| f05-07 | 代码 | proc = await ctx.shell.execute({ ...spec, signal }) | 文案 |
| f05-08 | 标注 | 36 | 固定 |
| f05-09 | 代码 | export const inject = ['tools', 'shell', | 文案 |
| f05-10 | 代码 | 'systemPrompt', 'shellEnv', 'workingDirectory'] | 文案 |
| f05-11 | 要点 | 整个工具层，没有出现过执行器类名 | 文案 |
| f05-12 | 要点 | 只认 ctx.shell | 文案 |
| f05-13 | 代码 | peerDependencies | 文案 |
| f05-14 | 代码 | @deepseek-ai/dsh-shellworkspace:* | 文案 |
| f05-15 | 代码 | dependencies | 文案 |
| f05-16 | 代码 | @deepseek-ai/schemasteryworkspace:~ | 文案 |
| f05-17 | 代码 | devDependencies | 文案 |
| f05-18 | 代码 | @deepseek-ai/dsh-bash-localworkspace:* | 文案 |
| f05-19 | 要点 | 只有测试用它 | 文案 |
| f05-20 | 要点 | 两个提供方，都不在运行期依赖里 | 文案 |
| f05-21 | 要点 | 缺席两种 | 文案 |
| f05-22 | 要点 | inject 缺席 | 文案 |
| f05-23 | 要点 | ctx.get 缺席 | 文案 |
| f05-24 | 代码 | PENDING | 文案 |
| f05-25 | 代码 | unavailable | 文案 |
| f05-26 | 要点 | 插件不启动 · 加载时就要 | 文案 |
| f05-27 | 要点 | 工具照常注册，只这一支报错 | 文案 |
| f05-28 | 代码 | ToolContextUnavailableError | 文案 |
| f05-29 | 引用 | packages/shell/tool-bash/src/index.ts:36,251,320 · package.json:36,49-51,60 | 文件:packages/shell/tool-bash/src/index.ts:36,251,320;packages/shell/tool-bash/package.json:36,49-51,60 |

## F6 五种挂法，选错要重写

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 把能力挂上去，五种形态 | 文案 |
| f06-02 | 要点 | 形态 | 文案 |
| f06-03 | 要点 | 键 | 文案 |
| f06-04 | 要点 | 判据 | 文案 |
| f06-05 | 要点 | 出处 | 文案 |
| f06-06 | 标注 | 01 | 固定 |
| f06-07 | 要点 | 命名注册表 | 文案 |
| f06-08 | 代码 | ctx.llm | 文案 |
| f06-09 | 要点 | 多个提供方并列，只拒绝重名 | 文案 |
| f06-10 | 代码 | Map<string, AdapterRegistration> | 文案 |
| f06-11 | 引用 | packages/llm/llm/src/index.ts:336-337 | 文件:packages/llm/llm/src/index.ts:336-337 |
| f06-12 | 标注 | 02 | 固定 |
| f06-13 | 要点 | 单槽 | 文案 |
| f06-14 | 代码 | ctx.browserUse | 文案 |
| f06-15 | 要点 | 只存一个，第二次注册无条件抛错 | 文案 |
| f06-16 | 代码 | BrowserUseProviderName | 文案 |
| f06-17 | 引用 | packages/browser-use/browser-use/src/index.ts:16,35-38 | 文件:packages/browser-use/browser-use/src/index.ts:16,35-38 |
| f06-18 | 标注 | 03 | 固定 |
| f06-19 | 要点 | 有序尝试 | 文案 |
| f06-20 | 要点 | 认证链传输层 | 文案 |
| f06-21 | 要点 | 按注册顺序问，首个存活 Peer 赢 | 文案 |
| f06-22 | 代码 | AuthenticationProvider | 文案 |
| f06-23 | 引用 | packages/client/connection/src/authentication.ts:44-55 | 文件:packages/client/connection/src/authentication.ts:44-55 |
| f06-24 | 标注 | 04 | 固定 |
| f06-25 | 要点 | 每上下文一实例 | 文案 |
| f06-26 | 代码 | ctx.shell | 文案 |
| f06-27 | 要点 | 没有注册表，只有一个名额 | 文案 |
| f06-28 | 代码 | service "shell" has been registered at <…> | 文案 |
| f06-29 | 引用 | vendor/cordis/src/reflect.ts:326 | vendor/cordis/src/reflect.ts:326 |
| f06-30 | 标注 | 05 | 固定 |
| f06-31 | 要点 | 注册即绑定 | 文案 |
| f06-32 | 代码 | ctx.credentials | 文案 |
| f06-33 | 要点 | 插件名就是凭据作用域的键 | 文案 |
| f06-34 | 代码 | RECORD_SCOPE = 'llm-pi-ai' | 文案 |
| f06-35 | 引用 | packages/credentials/credentials/src/index.ts:205-214 | 文件:packages/credentials/credentials/src/index.ts:205-214 |
| f06-36 | 要点 | 形态在发布时就定了 | 文案 |
| f06-37 | 要点 | 选错，消费方要全部重写。这一条是判断，不是仓库里写着的。 | 文案 |

## F7 判据与下一个问题

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 带走一条判据 | 文案 |
| f07-02 | 要点 | 消费方写 inject 还是 ctx.get， | 文案 |
| f07-03 | 要点 | 决定缺席时是停摆还是降级。 | 文案 |
| f07-04 | 要点 | inject 缺席→PENDING packages/shell/tool-bash/src/index.ts:36 | 文件:packages/shell/tool-bash/src/index.ts:36 |
| f07-05 | 要点 | ctx.get 缺席→unavailable packages/shell/tool-bash/src/index.ts:592 | 文件:packages/shell/tool-bash/src/index.ts:592 |
| f07-06 | 要点 | 两边都合法；选哪边是设计。 | 文案 |
| f07-07 | 要点 | 插件之间，怎么“听见”彼此？ | 文案 |
| f07-08 | 要点 | 下一集事件 | 文案 |
