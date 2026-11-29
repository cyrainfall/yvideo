# FACTS — ep09《生命周期》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-29 的工作区读取；工作区虽有少量未提交改动，但**本表引用的所有文件均无改动**（核对方式见每行）。
复核命令一律在 DSH 仓库根执行。

## 一、effect 与 disposer（Cordis 内核）

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| fiber 生命周期六态：PENDING / LOADING / ACTIVE / FAILED / UNLOADING / DISPOSED | `vendor/cordis/src/fiber.ts:177-184` | `sed -n '177,184p' vendor/cordis/src/fiber.ts` |
| fiber 的初始状态就是 PENDING（`public state = FiberState.PENDING`） | `vendor/cordis/src/fiber.ts:222` | `sed -n '222p' vendor/cordis/src/fiber.ts` |
| effect 契约：`execute` 立即运行；disposer 在「调用返回的 disposer」或「fiber 卸载」先到者时按**逆序**运行；重复调用 no-op；已 dispose 的 fiber 上注册抛 `INACTIVE_EFFECT` | `vendor/cordis/src/fiber.ts:431-439`（注释）、实现 `:446` | `sed -n '431,446p' vendor/cordis/src/fiber.ts` |
| 逆序的实现就是一行：`disposables.splice(0).reverse()` 后逐个跑 | `vendor/cordis/src/fiber.ts:459` | `sed -n '459p' vendor/cordis/src/fiber.ts` |
| `ctx.on` 本身就是 effect：事件注册内部走 `this.ctx.fiber.effect(...)`，监听器随 fiber 卸载自动移除 | `vendor/cordis/src/events.ts:269-273`（`register()` 内）、契约注释 `:285-287` | `sed -n '267,290p' vendor/cordis/src/events.ts` |
| `assertActive()`：fiber 已 dispose 时抛 `CordisError('INACTIVE_EFFECT')` | `vendor/cordis/src/fiber.ts:379-381`；错误码定义 `:202` | `sed -n '379,381p' vendor/cordis/src/fiber.ts` |
| 本仓库真实用例：`api-remotes` 用 effect 登记 Gateway 注册并带 label；`deepseek-account` 用 async disposer 收尾登出 | `packages/api/remotes/src/index.ts:42-46`；`packages/account/deepseek-account/src/index.ts:177` | `sed -n '42,46p' packages/api/remotes/src/index.ts` |

## 二、PENDING：缺依赖的静默

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 依赖不可用时 `_checkImpl` 只删记账（`delete this._store[name]`），不报任何错 | `vendor/cordis/src/fiber.ts:625-627` | `sed -n '625,627p' vendor/cordis/src/fiber.ts` |
| inject 列表有缺口 → epoch 置 INACTIVE → fiber 回到 PENDING | `vendor/cordis/src/fiber.ts:639-645`（`_refresh`） | `sed -n '639,645p' vendor/cordis/src/fiber.ts` |
| `_getState`：无错误且 epoch 未激活 → PENDING（PENDING 不是异常路径，是常态判定） | `vendor/cordis/src/fiber.ts:601-606` | `sed -n '601,606p' vendor/cordis/src/fiber.ts` |
| `dsh-tools` 自己 inject `systemPrompt`：缺 system-prompt 时 tools 停 PENDING | `packages/core/tools/src/index.ts:100` | `sed -n '100p' packages/core/tools/src/index.ts` |
| 下游连带：`agent-loop` inject 六个服务（agents / sessions / llm / tools / systemPrompt / sessionProjections），tools 停则它跟着停 | `packages/core/agent-loop/src/index.ts:291` | `sed -n '291p' packages/core/agent-loop/src/index.ts` |
| HMR 自己 inject `timer`：缺 timer 服务它同样停 PENDING | `packages/boot/hmr/src/index.ts:212` | `sed -n '210,212p' packages/boot/hmr/src/index.ts` |

## 三、HMR：先卸载，再加载

| 事实 | 出处 | 复核方式 |
|---|---|---|
| HMR reload 的顺序：先 `ctx.registry.delete(plugin)`（触发卸载），`await` 所有 fiber 卸载完成，然后 `reload(replacement, …)` 加载新代码 | `packages/boot/hmr/src/index.ts:711-712`、`:719` | `sed -n '709,720p' packages/boot/hmr/src/index.ts` |
| 替换失败会回滚：恢复缓存并把旧插件重新挂回去 | `packages/boot/hmr/src/index.ts:728-749`（`rollback()` 在 `:729`） | `sed -n '728,749p' packages/boot/hmr/src/index.ts` |
| `hmr/reload` 事件在整轮替换完成后发出 | `packages/boot/hmr/src/index.ts:753`（emit）；声明 `:40` | `sed -n '753p' packages/boot/hmr/src/index.ts` |
| restart 等价于「按当前配置先 dispose 再立即重载」，与 HMR 同一条卸载-加载路径 | `vendor/cordis/src/fiber.ts`（`restart()` 契约，ch24 归纳；演示走 `fiber.restart()`） | 演示脚本 `probe/leak-probe.ts` |

## 四、Config：双面人与三态

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `Config` 双重身份：同名导出 TS 接口 + 运行时 schema；本仓库真实例子同时把 `apiKeyEnv` 标成 `.volatile()` | `packages/llm/llm-deepseek-api-key/src/config.ts:18-21`（interface）、`:22-26`（schema，`.volatile()` 在 `:25`） | `sed -n '18,26p' packages/llm/llm-deepseek-api-key/src/config.ts` |
| volatile 的读法：`config.apiKeyEnv.get()`，读的是稳定引用的当前值 | `packages/llm/llm-deepseek-api-key/src/config.ts:44` | `sed -n '44p' packages/llm/llm-deepseek-api-key/src/config.ts` |
| 配置验证：`runtime.Config['~standard'].validate(config)`，失败抛 `ValidationError`（带字段路径） | `vendor/cordis/src/fiber.ts:80-91` | `sed -n '80,91p' vendor/cordis/src/fiber.ts` |
| `rawConfig`：原始输入，不求值表达式、不校验，为下次激活保留 | `vendor/cordis/src/fiber.ts:669-671` | `sed -n '669,671p' vendor/cordis/src/fiber.ts` |
| `effectiveConfig`：激活传给插件的那一版；**激活前 undefined、卸载后仍可读**——判活性必须看 `state` | `vendor/cordis/src/fiber.ts:683-689` | `sed -n '683,689p' vendor/cordis/src/fiber.ts` |
| `resolveConfig(config)`：用 `internal/config` 钩子与运行时 schema 对候选**试算**——不发布、不替换原文、不提交 volatile | `vendor/cordis/src/fiber.ts:697-702` | `sed -n '697,702p' vendor/cordis/src/fiber.ts` |

## 五、现场演示收据（已录，可重跑）

真跑出来的，脚本在 `probe/`，收据在 `demo/receipts-s2/E03-lifecycle/`：

| 收据 | 内容 | 重跑 |
|---|---|---|
| `demo/receipts-s2/E03-lifecycle/leak-probe.txt` | 裸 timer 三轮采样 1 → 2 → 3（旧实例全部存活）；effect 版 1 → 1 → 1（每轮 restart 前 disposer 先跑）；inject 缺提供方 → `fiber state: PENDING`，apply 从未运行，无任何报错 | `npx tsx probe/leak-probe.ts` |

CONTENT.md 的出处写 `采集:demo/receipts-s2/E03-lifecycle/<文件>`，G11 才能回链。
