# CONTENT — ep09《生命周期》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再动 HTML 版式。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.09 · 第二季 | 固定 |
| c-03 | 要点 | LIFECYCLE / 热替换 | 自有:封面英文母题；热替换一词正文 F9 标题有 |
| c-04 | 标题 | 生命周期 | 固定 |
| c-05 | 副标 | 一张归还单，三轮不漏 | 文案 |
| c-06 | 代码 | effect | 文案 |
| c-07 | 代码 | disposer | 文案 |
| c-08 | 代码 | PENDING | 文案 |
| c-09 | 代码 | volatile | 文案 |
| c-10 | 代码 | HMR | 文案 |
| c-11 | 代码 | restart | 文案 |
| c-12 | 标注 | S02E03 · 登记 / 归还 / 逆序 | 固定 |

## F1 改一条，拆一遍

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 改一条，拆一遍 | 文案 |
| f01-02 | 副标 | 热替换凭什么不漏 | 文案 |
| f01-03 | 要点 | 改一条配置 → 整棵插件树重新挂载 | 文案 |
| f01-04 | 要点 | 挂上去不难，难的是拆 | 文案 |
| f01-05 | 代码 | setInterval | 采集:demo/receipts-s2/E03-lifecycle/leak-probe.txt |
| f01-06 | 要点 | 拆不干净：每改一次，多漏一份 | 文案 |
| f01-06b | 要点 | 一个裸定时器，重挂三轮，三份回调在同时跑 | 文案 |
| f01-07 | 引用 | vendor/cordis/src/fiber.ts:177-184 | 文件:vendor/cordis/src/fiber.ts:177-184 |

## F2 领资源，签归还单

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 领资源，签归还单 | 文案 |
| f02-02 | 要点 | 加载期间建立的一切注册，都叫 effect | 文案 |
| f02-03 | 要点 | effect 副作用单元 | 文案 |
| f02-03b | 要点 | disposer 归还单 | 文案 |
| f02-04 | 要点 | 连事件监听器都是 | 文案 |
| f02-05 | 代码 | return this.ctx.fiber.effect(() => { | 文件:vendor/cordis/src/events.ts:269 |
| f02-06 | 要点 | 卸载自动撤销，作者一条清理代码都不用写 | 文案 |
| f02-07 | 引用 | vendor/cordis/src/events.ts:269-273 | 文件:vendor/cordis/src/events.ts:269-273 |

## F3 正着建，倒着拆

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 正着建，倒着拆 | 文案 |
| f03-02 | 要点 | 登记顺序 1 · 2 · 3 · 4 → 拆卸顺序 4 · 3 · 2 · 1 | 文案 |
| f03-02b | 标注 | 登记 · 加载期间 | 文案 |
| f03-02c | 标注 | 拆卸 · 卸载期间 | 文案 |
| f03-03 | 代码 | for (const disposable of disposables.splice(0).reverse()) { | 文件:vendor/cordis/src/fiber.ts:459 |
| f03-04 | 要点 | 多张异步归还单：并发跑 顺序依赖 → 并进同一张单，依次等待 | 文案 |
| f03-05b | 图例 | 1 2 3 4 | 文案 |
| f03-05c | 图例 | 4 3 2 1 | 文案 |
| f03-06 | 引用 | vendor/cordis/src/fiber.ts:459 | 文件:vendor/cordis/src/fiber.ts:459 |

## F4 等着，不是坏了

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 等着，不是坏了 | 文案 |
| f04-02 | 代码 | PENDING | 文案 |
| f04-02b | 图例 | LOADING ACTIVE | 文案 |
| f04-03 | 要点 | 不报错，不退出，apply 从不运行 | 文案 |
| f04-04 | 要点 | 它在等——提供方可能稍后才挂上 | 文案 |
| f04-05b | 图例 | systemPrompt → dsh-tools → agent-loop | 文件:packages/core/agent-loop/src/index.ts:291 |
| f04-05 | 代码 | static inject = ['systemPrompt'] | 文件:packages/core/tools/src/index.ts:100 |
| f04-06 | 标注 | dsh-tools 自己的硬依赖 | 文案 |
| f04-07 | 要点 | 缺一个，工具停摆，下游六个全停 | 文案 |
| f04-08 | 引用 | packages/core/tools/src/index.ts:100 | 文件:packages/core/tools/src/index.ts:100 |
| f04-09 | 引用 | packages/core/agent-loop/src/index.ts:291 | 文件:packages/core/agent-loop/src/index.ts:291 |
| f04-10 | 要点 | 全程一声不吭，所以 pending 最容易背锅 | 文案 |

## F5 三轮对照

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 三轮对照 | 文案 |
| f05-02 | 副标 | 同一插件，两种写法，各 restart 三轮 | 文案 |
| f05-03 | 标注 | A 裸 timer | 文案 |
| f05-04 | 数据 | 1 → 2 → 3 | 采集:demo/receipts-s2/E03-lifecycle/leak-probe.txt |
| f05-05 | 标注 | B ctx.effect | 文案 |
| f05-06 | 数据 | 1 → 1 → 1 | 采集:demo/receipts-s2/E03-lifecycle/leak-probe.txt |
| f05-07 | 要点 | 每轮重挂前，归还单先兑现，旧实例拆得干干净净 | 文案 |
| f05-08 | 代码 | fiber state: PENDING | 采集:demo/receipts-s2/E03-lifecycle/leak-probe.txt |
| f05-09 | 要点 | 从头到尾，没有一声报错 | 文案 |
| f05-10 | 引用 | demo/receipts-s2/E03-lifecycle/leak-probe.txt | 文件:demo/receipts-s2/E03-lifecycle/leak-probe.txt |

## F6 一份配置，两个身份

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 一份配置，两个身份 | 文案 |
| f06-02 | 要点 | 同一个名字，导出两次 | 文案 |
| f06-02b | 代码 | Config | 文案 |
| f06-02c | 要点 | 类型给编译器 | 文案 |
| f06-02d | 要点 | 校验表给加载器 | 文案 |
| f06-02e | 要点 | 一次是类型 | 文案 |
| f06-02f | 要点 | 一次是校验表 | 文案 |
| f06-03 | 代码 | export interface Config extends ProtocolConfig, ... | 文件:packages/llm/llm-deepseek-api-key/src/config.ts:18 |
| f06-04 | 代码 | export const Config = z.object({ | 文件:packages/llm/llm-deepseek-api-key/src/config.ts:22 |
| f06-06 | 要点 | 普通对象冒充 → 校验形同虚设；校验失败 → FAILED，错误精确到字段 | 文案 |
| f06-08 | 引用 | packages/llm/llm-deepseek-api-key/src/config.ts:18-26 | 文件:packages/llm/llm-deepseek-api-key/src/config.ts:18-26 |

## F7 三种读法

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 三种读法 | 文案 |
| f07-02 | 代码 | rawConfig | 文案 |
| f07-02b | 要点 | 等下一次激活 | 文案 |
| f07-03 | 要点 | 原文：只保留输入，不求值、不校验 | 文案 |
| f07-04 | 代码 | effectiveConfig | 文案 |
| f07-04b | 要点 | 激活时真正交给插件的那一版 | 文案 |
| f07-05 | 要点 | 卸载后仍可读 → 判活看 state | 文案 |
| f07-06 | 代码 | resolveConfig | 文案 |
| f07-07 | 要点 | 试算：校验候选值，不发布、不落账 | 文案 |
| f07-07b | 要点 | 判断插件活没活，得看状态，别看配置 | 文案 |
| f07-01b | 副标 | 配置还有三种读法，各管各的事 | 文案 |
| f07-08 | 引用 | vendor/cordis/src/fiber.ts:669-702 | 文件:vendor/cordis/src/fiber.ts:669-702 |

## F8 换电池，不停机

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 换电池，不停机 | 文案 |
| f08-01b | 副标 | 还有一种字段，改了不用重挂 | 文案 |
| f08-02 | 代码 | volatile | 文案 |
| f08-03 | 要点 | 值变 → 只更新引用，不重挂载 | 文案 |
| f08-04 | 要点 | 读到的值，只在本操作内有效 | 文案 |
| f08-05 | 代码 | return { ...protocolOptions(config), apiKeyEnv: config.apiKeyEnv.get() } | 文件:packages/llm/llm-deepseek-api-key/src/config.ts:44 |
| f08-06 | 要点 | 所以它只配给每次操作都重新读的字段 | 文案 |
| f08-07 | 引用 | packages/llm/llm-deepseek-api-key/src/config.ts:25,44 | 文件:packages/llm/llm-deepseek-api-key/src/config.ts:25 |

## F9 热替换没有魔法

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 热替换没有魔法 | 文案 |
| f09-02 | 代码 | HMR | 文案 |
| f09-02b | 标注 | 1 删掉旧插件 | 文案 |
| f09-02c | 标注 | 2 等所有归还单兑现完 | 文案 |
| f09-02d | 标注 | 3 才加载新代码 | 文案 |
| f09-03 | 代码 | this.ctx.registry.delete(plugin) | 文件:packages/boot/hmr/src/index.ts:711 |
| f09-04 | 代码 | await Promise.all(fibers.map(({ fiber }) ... | 文件:packages/boot/hmr/src/index.ts:712 |
| f09-05 | 代码 | await reload(replacement, fibers, replacements, activated) | 文件:packages/boot/hmr/src/index.ts:719 |
| f09-06 | 要点 | 失败 → 回滚，把旧插件重新挂回去 | 文案 |
| f09-07 | 要点 | HMR 自己 inject timer —— 缺了它，自己停 PENDING | 文案 |
| f09-08 | 引用 | packages/boot/hmr/src/index.ts:212,711-719 | 文件:packages/boot/hmr/src/index.ts:212 |

## F10 带走什么

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f10-01 | 标题 | 带走什么 | 文案 |
| f10-02 | 要点 | 先问：这份资源归谁管 | 文案 |
| f10-03 | 要点 | 判据 · 框架建的，不用管；框架外的，签归还单 | 文案 |
| f10-04 | 要点 | 判据 · 缺依赖是在等，不是坏了 | 文案 |
| f10-05 | 要点 | 判据 · 换电池，不用停机 | 文案 |
| f10-06 | 要点 | 语法课结业：接缝 · 事件 · 可逆 | 文案 |
| f10-07 | 标注 | NEXT · EP.10 编排栈 | 固定 |
