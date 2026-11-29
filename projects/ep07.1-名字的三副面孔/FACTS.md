# FACTS — EP07.1《名字的三副面孔》· 上屏事实表

> 核对对象：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`）
> 核对时间：2026-11-28 22:3x–22:5x +0800（本机）
> 规则：每一行的名字、字段、数字、引文都能按 `文件:行` 查到；表内路径全是**仓库相对路径**。
> 收据：`projects/dsh-anatomy/demo/receipts-s2/E07-1-position/`（`erasure.txt`、`probe-output.txt`）。
> 本片是 EP07 的补丁集，因此这张表有两部分：**A 正面事实**（支撑旁白）、**B 修正清单**（EP07 说错或说漏的）。

---

## 表 A · 上屏断言

| # | 上屏断言 | 文件:行 | 原文摘录 | 备注 |
|---|---|---|---|---|
| 1 | 名字在**编译期**是一个类型成员 | `packages/shell/shell/src/index.ts:30-34` | `declare module '@deepseek-ai/cordis' { interface Context { shell: ShellExecutor } }` | 声明合并；只给检查器看 |
| 2 | 这一块编译后**从产物里消失** | `packages/shell/shell/lib/index.js`（全文） | `grep -c "interface Context"` → **0**；`grep -c "abstract resolve"` → **0** | 收据 `erasure.txt` |
| 3 | 它只活在**声明文件**里 | `packages/shell/shell/lib/types/index.d.ts:14` | `declare module '@deepseek-ai/cordis' {` | 同一次构建的另一个产物 |
| 4 | 名字在**运行期**由构造交出去 | `packages/shell/shell/src/index.ts:64-67` | `export abstract class ShellExecutor extends Service {` / `constructor(ctx: Context) { super(ctx, 'shell') }` | 物理上就是这一行 |
| 5 | 类会活到产物里 | `packages/shell/shell/lib/index.js:83` | `var ShellExecutor = class extends Service {` | 与 #2 对照，是本片 F2 的核心对照 |
| 6 | 抽象方法只有两个 | `packages/shell/shell/src/index.ts:84`、`:93` | `abstract resolve(request: ShellExecRequest): ShellExecSpec` / `abstract execute(spec: ShellExecSpec): Promise<ShellExecution>` | 定义"形状"的全部 |
| 7 | 唯一的默认实现是 getter | `packages/shell/shell/src/index.ts:74-76` | `get sandboxMode(): SandboxMode \| undefined { return undefined }` | 编译后成 `get sandboxMode() {}` |
| 8 | `super` 内部转给 `provide` | `vendor/cordis/src/service.ts:45-62` | `constructor(protected ctx: Context, name: string)` … `self.ctx.reflect.provide(name, self, this[symbols.check])` | 占位发生在这里 |
| 9 | 第二个实现**抛错** | `vendor/cordis/src/reflect.ts:326`（`provide()` 起 `:313`） | ``throw new Error(`service "${name}" has been registered at <${this.store[key].ctx.fiber.name}>`)`` | 探针实测同文案（`[1]`） |
| 10 | `ctx` 是 **Proxy** | `vendor/cordis/src/context.ts:76` | `const self = new Proxy<this>(this, ReflectService.handler)` | 每次读属性都过一次陷阱 |
| 11 | 读属性会**检查 inject** | `vendor/cordis/src/reflect.ts:176-212` | `const error = new Error(\`cannot get property "${prop}" without inject\`)` … `if (!result) throw error` | 报错文案不是 "not found"，是 **without inject** |
| 12 | 未声明直接读**当场抛** | 收据 `probe-output.txt` | `cannot get property "demo" without inject` | 探针 `[2a]` |
| 13 | `ctx.get` 是**另一条路** | `vendor/cordis/src/reflect.ts:269-279` | `get(name, strict = true) { return … this._getImpl(name, strict)?.value }` / `if (strict && impl.ctx.fiber.state !== FiberState.ACTIVE) return` | 不看 `inject`，没有就 `undefined` |
| 14 | 同一上下文里 `get` 拿得到 | 收据 `probe-output.txt` | `[2b] ctx.get 查表 → provided` | 探针 `[2b]`，与 `[2a]` 同上下文 |
| 15 | **一个隔离作用域一格** | `vendor/cordis/src/context.ts:126-130` | “Below the returned context, reads and writes of the service `name` resolve against the new label instead of the parent's, so a different implementation can be provided without affecting the parent scope.” | 本片 F5 的依据 |
| 16 | 两个实现**可以共存** | 收据 `probe-output.txt` | `[3] root 看到 → root-impl ｜ child 看到 → child-impl` | 探针 `[3]`，实测 |
| 17 | `PENDING` 的权威含义 | `vendor/cordis/src/fiber.ts:172-179` | `` `PENDING` — waiting for required services `` | "停摆"不是失败，是等 |
| 18 | 消费方的两条路有真实对照 | `packages/shell/tool-bash/src/index.ts:36`、`:592` | `export const inject = ['tools', 'shell', …]` / `let foregroundOnly = ctx.get('jobs') === undefined ? …` | 同一文件里的正反两例 |
| 19 | 能力表由**声明**扫出来 | `scripts/cordis-walk.ts:63-78` | “Every `key: Type` property a `declare module '@deepseek-ai/cordis'` Context merge declares…” | 解释了为什么键名必须是字符串字面量 |

## 表 B · 修正清单（EP07 说错或说漏的地方）

| # | EP07 的说法 | 仓库实际 / 更准的说法 | 本片怎么处理 |
|---|---|---|---|
| 1 | 「定义是类，不是一个名字」（F3） | 对，但**没给理由**。理由是 `interface` 编译后不存在（表 A #2），运行期没有占位者 | F2 整帧补理由，并用擦除收据当证据 |
| 2 | 「一个上下文，这个位置只容一个实现」（F3） | 精度不够。实际是**一个隔离作用域一格**（表 A #15、#16），跨作用域可各有一份 | F5 明说"上一集措辞不够准"，给出修正句 |
| 3 | 「第二个实现装载进来，直接抛错」（F3） | 对，且抛错在框架、不在 shell 包（表 A #9） | F3 重述，并把 `reflect.ts:326` 打出画面 |
| 4 | 「消费方只认键」（F5） | 对，但没讲**为什么读一次就可能抛错**（代理 + inject 检查，表 A #10、#11） | F4 用转门 + 两条箭头解释 |
| 5 | 「缺席也分两种」（F5） | 对，且这两条在**同一文件里**有正反对照（表 A #18） | F6 复述判据，并指向这一对 |

## 分级

### 一、已核对（可直接上屏）

表 A 全 19 行。其中 #2、#14、#16 是**运行期实测**（不是读代码推的）：`erasure.txt` 与 `probe-output.txt` 是原始输出，未编辑。

### 二、属于判断句（不要说成"仓库事实"）

| 说法 | 性质 |
|---|---|
| 「接口编译之后不存在，这不是风格，是语言本身的事实」 | TypeScript 的语言事实（可用 #2 的同一收据佐证），**不是本仓库的设计选择** |
| 「记住这个，接缝就没有神秘的部分」 | 教学判断，允许 |

### 三、不能上屏的

| 想法 | 为什么不行 |
|---|---|
| 「一个上下文只容一个实现」 | 已被 #15/#16 推翻（更准确的说法见修正清单 #2） |
| 「`ctx` 是全局单例」 | 每个插件一个 ctx，继承父级；探针 `[3]` 就是反例 |
| 「ctx 是 DI 容器的公开 API」 | `store` 是内部结构，没有"列出所有服务"的方法；枚举要走 inspect provider |

## 探针（本片唯一的真跑）

文件：`episodes/ep07.1/probe/position-probe.ts`（40 行，可直接重跑）
命令（在 `yvideo` 仓库根）：`npx tsx projects/dsh-anatomy/episodes/ep07.1/probe/position-probe.ts`
依赖：`/Users/cyx/repo/deepseek-harness` 里 vendored 的 cordis 源码（相对路径导入，**不装包、不改仓库**）

输出（2026-11-28 22:52 +0800，`d98f5d6851`）：

```
[1] 第二个实现 → service "demo" has been registered at <Demo>
[2a] 未声明 inject 直接读 → cannot get property "demo" without inject
[2b] ctx.get 查表 → provided
[3] root 看到 → root-impl ｜ child 看到 → child-impl
```

> 说明：探针里服务名用 `demo` 而不是 `shell`——避免与真装的 `bash-sandbox` 抢同一格，也避免把"本机装了什么"误当成本片结论。屏幕上要展示 `shell` 的地方，用 `shell/src/index.ts` 的真源码，不用探针改名。
