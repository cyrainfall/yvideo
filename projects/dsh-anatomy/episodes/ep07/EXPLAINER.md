# EP07《接缝》· 讲透版

> 用途：给"看完片还没懂"的读者（包括我自己）的一份慢速版。不是新一集的稿子，是把 4 分 25 秒里塞的 56 句，展开到能自己复述的程度。
> 依据：`FACTS.md`（本集事实表）、`demo/receipts-s2/E01-inspect/receipts.md`；仓库 HEAD `d98f5d6851`。
> 读法建议：先看第 0、1 节（10 秒能懂的部分），再看第 3 节逐帧对照自己卡住的那一帧。

---

## 零、一句话

**接缝 = 一个能力被拆成三个角色（定义 / 提供方 / 消费方）；三方只共用一个键名，互不认识；因此换掉任何一侧，另一侧不用改。**

三个角色合起来才叫接缝——单独一个定义不是接缝，单独一个提供方也不是。这是全片最容易漏掉的一句；仓库词表的原文（`docs/glossary.zh.md:7`）就是这么定的：

> `seam`：一种包含三种角色的*可替换能力*……seam 是完整能力，绝不是其中一个角色。

## 一、先把"接缝"这个词拆开

### 缝是什么

衣服两块布接起来，接线处叫缝。缝的特点是：**它既是连接，也是可拆的地方**。焊死的不是缝。

软件里的"焊死"长这样：

```ts
import { LocalBashExecutor } from '@deepseek-ai/dsh-bash-local'
const ex = new LocalBashExecutor(ctx)
```

`A` 知道了 `B` 的名字、`B` 的类、`B` 的构造方式——这三件事任何一件变了，`A` 都得改。

接缝长这样：`A` 只写 `ctx.shell.execute(...)`。它知道"有个叫 shell 的东西能执行命令"，但不知道是谁在实现。

### 判据（拿这一句去量任何代码）

> **换掉一端，另一端要不要改？**
> 要改 → 焊死，不是缝。不改 → 是缝。

这条判据片子里没明说，但 F5 整帧都在证它：`tool-bash` 的 manifest 里，两个提供方都不在运行期依赖里。

## 二、为什么这台机器非要一堆缝

### 因为它没有内核

第一季的结论：这台机器拆到最后没有内核。这话不是"很简陋"，而是：

- 没有一个中央调度器可以特批、可以绕过、可以在前面拦一道；
- 每个能力都得由某个插件提供，而插件之间不许互相 import（否则又焊死）。

那凭什么不乱？

### 答案不是"插件很守规矩"，而是"变化被限制在少数口子上"

生成表 `docs/capability-seams.md` 的 121 行，按角色分四类：

| 角色 | 数量 | 是什么 | 能不能换 |
|---|---|---|---|
| `core` | 64 | 主干脊柱：能力骨架，绑在自己的包上 | 不按可替换设计 |
| `seam` | 36 | 可替换能力：三角色齐全 | 能换 |
| `service` | 20 | 独立服务：自己的事自己干，没有替换需求 | 不需要换 |
| `bundle` | 1 | 组合点 | — |

**只有 36 / 121 ≈ 30% 是可换的。** 这个比例才是秩序的来源：绝大多数东西固定，少数接缝承担全部变化。若 121 个都"可换"，那不叫灵活，叫没有形状。

### 两个数字不是一回事（F1 最容易糊的点）

| 数字 | 是什么 | 出处 |
|---|---|---|
| **248** | 这台机器 profile 里活着的**配置条目**数 | `Config.listConfigs` 的 `total_entries` |
| **121** | 这个**仓库定义**了多少个能力 | `docs/capability-seams.md:709-829`（生成文件） |

收据原文特意提醒：248 是「配置条目」，不是「插件数」。一个是"这台机器装了什么"，一个是"这套软件定义了多少能力"。片子里两个数字挨着出现，没交代层次，观众很容易当成同一件事的两种说法。

## 三、逐帧重讲

### F2 · 三个位置

画面上一条横线（接缝线 = `ctx.shell`），上面是定义，左下是提供方，右下是消费方，**提供方和消费方之间没有箭头**。

没有箭头是因为：有箭头就代表"认识"。接缝的全部意义就是这两边互不认识。

| 角色 | 这份仓库里是谁 | 干什么 | 出处 |
|---|---|---|---|
| 定义 | `@deepseek-ai/dsh-shell` | 拥有 `ctx.shell` 这个键，规定它的形状 | `packages/shell/shell/src/index.ts:30-32,64-66` |
| 提供方 | `bash-local`、`bash-sandbox`（另有 `pwsh-local`） | 真正执行命令 | `bash-local/src/index.ts:97`、`bash-sandbox/src/index.ts:45` |
| 消费方 | `tool-bash`（给模型的 bash 工具）、`tool-pwsh` | 真正用这个能力 | `tool-bash/src/index.ts:2`、`tool-pwsh/src/index.ts:2-5` |

缺一个会怎样：

- **没有定义** → 没有键，两边连"说什么"都没有共同语言；
- **没有提供方** → 键在、没人填，消费方若硬依赖就停摆（`PENDING`）；
- **没有消费方** → 有能力没人用，缝空着。

### F3 · 定义是类，不是一个名字

这一帧最反直觉，片子里只给了结论。

**因为 TypeScript 的 `interface` 编译之后不存在。** 它只是编译期的形状说明书，运行期没有实体；而运行时"取一个能力"必须有个真东西能取。

所以定义是两半，缺一不可：

```ts
// 第一半：编译期 —— 让 ctx.shell 有类型，写代码有补全、有检查
declare module '@deepseek-ai/cordis' {
  interface Context { shell: ShellExecutor }
}

// 第二半：运行期 —— 真正把 'shell' 这个键交出去
export abstract class ShellExecutor extends Service {
  constructor(ctx: Context) { super(ctx, 'shell') }
}
```

（`packages/shell/shell/src/index.ts:30-32` 与 `:64-66`）

- 只有第一半：能写、不能跑（`ctx.shell` 是 `undefined`）；
- 只有第二半：能跑、没类型（编译器和编辑器都不知道它长什么样）。

**"一个名额"是什么意思**：`ctx` 内部就是一张「key → 实现」的表。`super(ctx,'shell')` 就是往这张表里占一格。没有注册函数、没有候选列表——第二个实现进来时无处可放，直接抛：

```
service "shell" has been registered at <…>
```

这段抛错**不在 shell 包里**，在 `vendor/cordis/src/reflect.ts:326`。也就是：一个服务名一个实现，是整个框架的地基规则，不是 shell 包自己加的洁癖。片子专门提了这一句，因为它决定"这是设计，还是偶然"。

### F4 · 提供方是继承，不是重写

```
ShellExecutor（抽象类 · 定义）
  └─ LocalBashExecutor（本地执行器）        inject = ['subprocess']
       └─ SandboxBashExecutor（沙箱执行器）  inject = ['subprocess','sandbox','sandboxPolicy']
```

（`bash-local/src/index.ts:97-98`；`bash-sandbox/src/index.ts:45-46`）

沙箱不是照抽象类重写一遍，而是**继承本地执行器，只改"怎么执行"**。所以换提供方带来的是**依赖面的差异**，不是接口的差异：沙箱那个多要两个东西（沙箱、沙箱策略）才能干活。

**一处需要准确的地方**：本机运行时的插件行里只有 `bash-sandbox` 一条，没有 `bash-local`——因为 `bash-sandbox` 直接继承了 `bash-local` 的执行机制，`bash-local` 在这台机器上是**库依赖**，不是独立插件（见 `demo/receipts-s2/E01-inspect/receipts.md` 收据 3）。片子里说"装的是 Bash 的两个"，严格说是"装了一个，它继承另一个"。不影响结论，但被懂行的人抓住会显松。

### F5 · 消费方只认键

```ts
const defaultMode = ctx.shell.sandboxMode            // tool-bash:251
proc = await ctx.shell.execute({ ...spec, signal })  // tool-bash:320
```

整个工具层没出现过任何一个执行器的类名——这是"只认键"的字面证据。

依赖表把它钉死：

| 位置 | 内容 | 说明 |
|---|---|---|
| `peerDependencies` | `@deepseek-ai/dsh-shell` | 编译期要形状，运行期不占依赖 |
| `dependencies` | 只有 `schemastery` | 运行期真的只有一个 |
| `devDependencies` | `@deepseek-ai/dsh-bash-local` | 测试用 |

（`packages/shell/tool-bash/package.json:36,49-51,60`）

所以"不 import 提供方"不是口号，是 manifest 里查得到的事实。

### F5 后半 · 缺席的两种（全片唯一能带走的判据）

能力没装时行为如何，取决于消费方**怎么要**它。运行时合约自己写着两条通道（`Service.listService {service:"shell"}` 的 `access`）：

```json
"optional":       { "expression": "ctx.get(\"shell\")", "requiresUndefinedCheck": true },
"hardDependency": { "inject": ["shell"],             "expression": "ctx.shell" }
```

| 写法 | 语义 | 缺席时 | 后果 |
|---|---|---|---|
| `inject = ['shell']` | 硬依赖 | 插件**不激活**，状态 `PENDING` | 停摆：这块功能整片不出现 |
| `ctx.get('shell')` | 可选依赖 | 正常启动，用到时得到 `undefined` | 降级：功能在，个别分支报错 |

`PENDING` 的权威解释在框架里：`vendor/cordis/src/fiber.ts:172-179` —— "waiting for required services"。它**不是失败**：依赖出现后会自动激活（`_refresh()` 在任一 inject 缺失时把 epoch 置为 `INACTIVE`，依赖出现后 `_reload()`）。

真实的一对例子，就在同一个文件：

- **硬**：`tool-bash/src/index.ts:36` 把 `shell` 放进 `inject`。shell 不在，工具不启动。
- **软**：同文件 `:592` `ctx.get('jobs') === undefined` → `foregroundOnly`。工具照常注册，只是没有后台任务；真要用到后台时抛 `ToolContextUnavailableError`。

**判据**：消费方写 `inject` 还是 `ctx.get`，决定缺席时是停摆还是降级。停摆干净但少一块；降级连续但要报错。两种都合法，选哪种是设计。

### F6 · 五种挂法

这一帧信息密度最高（五个新键名），但它其实只回答一个问题：**这个缝允许几个提供方，以及怎么选。**

| 形态 | 键 | 允许几个 | 怎么选 | 出处 |
|---|---|---|---|---|
| 命名注册表 | `ctx.llm` | 多个，各占一名 | 调用方按名字挑，只拒绝重名 | `llm/src/index.ts:336-337,383` |
| 单槽 | `ctx.browserUse` | 只有一个 | 先到先得，第二次注册无条件抛 | `browser-use/src/index.ts:35-38` |
| 有序尝试 | 认证链 | 多个 | 按注册顺序问，第一个活的赢 | `client/connection/src/authentication.ts:44-55` |
| 每上下文一实例 | `ctx.shell` | 一个，连名字都没有 | 只有一个名额 | `reflect.ts:326` |
| 注册即绑定 | `ctx.credentials` | 多个，名字即作用域 | 按插件名解析 | `credentials/src/index.ts:205-214` |

两个提醒：

1. **"有序尝试"那条在传输层**（浏览器怎么认证连上 Host），不在模型侧能力图里。片子里说了"传输层的缝"，一句带过，容易被听成同类。
2. **"选错要重写消费方"是判断，不是仓库事实。** 片子里标了"这一条是判断"，但说得太快，听起来像事实。

### F7 · 带走的那条

停摆 vs 降级。然后钩子：消费方不 import 提供方，那它们怎么听见彼此？→ **事件**（下一集）。

## 四、一张总图（文字版）

```
   定义 Definition
   ┌──────────────────────────────┐
   │ dsh-shell                    │  拥有 ctx.shell（键）
   │ abstract class ShellExecutor │  规定形状 + 占名额
   └───────────────┬──────────────┘
                   │ 键名（三方唯一的共同语言）
        ┌──────────┴──────────┐
  提供方 Provider        消费方 Consumer
  bash-local              tool-bash
    └ bash-sandbox        tool-pwsh
  inject 不同             只看键，不看人

  （提供方与消费方之间没有箭头：互不认识）
```

## 五、三个最容易卡住的点

1. **`interface` 编译后不存在** → 所以"定义"必须是类。这是 TypeScript 的事实，不是设计偏好。
2. **"一个名额"不是"只能注册一个"** → 是没有注册表可注册，键只有一格；第二个实现直接撞车，而抛错发生在 cordis，不在 shell 包。
3. **`inject` 与 `ctx.get` 是同一件事的两种要法** → 不是措辞差异，而是"缺席时停摆 vs 降级"的行为差异。

## 六、如果重做这一集，我会改的地方

| # | 改什么 | 为什么 |
|---|---|---|
| 1 | F1 明说 248 与 121 不是一层 | 两个大数字挨着出现，观众会当成同一件事 |
| 2 | 全片加一句定义："接缝是这三个角色的整体，不是其中任何一个" | 这是词表的核心定义，片中没有一句话说它 |
| 3 | F3 补半句"为什么不能是 interface" | 只给结论不给原因，等于让人背 |
| 4 | F6 拆成两帧，或把五行压到"允许多少个／怎么选"四个字上 | 五个新键名一次给完，记不住 |
| 5 | 术语首现给人话：`inject` = "我必须有它"，`ctx.get` = "有就用，没有就算" | 圈内词直接上，非目标观众会掉线 |

---

## 七、要素与关联（梳理版）

> 应"给我梳理接缝的要素和关联"而作。四层十一要素；关联分三类：正向六条（谁把谁交给谁）、规则三条（谁裁判谁）、负向三条（谁刻意不连谁）。

### 7.1 要素清单

**L1 · 本体层 —— seam 由什么构成**

| # | 要素 | 是什么 | 仓库实例 |
|---|---|---|---|
| 1 | 定义 Service Definition | 拥有键、规定形状；两半缺一不可：类型面（`declare module`）+ 运行面（抽象类 `super(ctx,'shell')`） | `dsh-shell` |
| 2 | 提供方 Service Provider | 继承定义占键干活；自带依赖面（`inject`） | `bash-local`、`bash-sandbox` |
| 3 | 消费方 Consumer | 只认键，不认人 | `tool-bash`、`tool-pwsh` |
| 4 | 键 key | 三方唯一共同语言；身兼三职：编译期类型成员 / 运行期表条目 / 依赖声明单位 | `'shell'` |

**L2 · 机制层 —— 宿主与裁判（全在 cordis）**

| # | 要素 | 是什么 | 出处 |
|---|---|---|---|
| 5 | Context 服务表 | 每上下文一张「服务名 → 实现」表 | `vendor/cordis/src/reflect.ts` |
| 6 | Service 基类 + 名额规则 | 定义继承 `Service` 才有占位能力；第二格抛错 | `shell/src/index.ts:64-66`；`reflect.ts:326` |
| 7 | fiber 生命周期 | `PENDING→LOADING→ACTIVE…`；inject 全齐才激活 | `fiber.ts:172-186,636-644` |

**L3 · 装配语法 —— 角色之间仅有的两种"要法"**

| # | 要素 | 语义 | 缺席时 | 例子 |
|---|---|---|---|---|
| 8 | `inject`（硬要） | 装配期就要，缺了插件不激活 | `PENDING` 停摆 | `tool-bash:36` |
| 9 | `ctx.get`（软要） | 用时才取 | `undefined` → `unavailable` 降级 | `tool-bash:592` |

**L4 · 规则与旁路**

| # | 要素 | 是什么 |
|---|---|---|
| 10 | 注册形态五式 | 决定多提供方怎么共存：命名注册表 `ctx.llm` / 单槽 `ctx.browserUse` / 有序尝试认证链 / 一个名额 `ctx.shell` / 注册即绑定 `ctx.credentials` |
| 11 | 事件（旁路） | seam 只交付能力不传消息；插件互相"听见"靠事件 → EP08 |

### 7.2 关系图

```
[1 定义] ──super 交出──▶ [4 键 'shell'] ──挂进──▶ [5 Context 服务表]
                              │
              ┌───────────────┴───────────────┐
              ▼ 占一格                        ▼ 只认键
        [2 提供方]                        [3 消费方]
      local ⊂ sandbox                   tool-bash / tool-pwsh
              ║                               ║
              ║ ◀──────── 无箭头 ────────▶    ║
                                                （互不认识）

[6 cordis 名额规则]：第二个实现 → 抛错（reflect.ts:326）
[7 fiber]：inject 齐才 ACTIVE，缺任一 → PENDING
[8 inject / 9 ctx.get]：要法决定缺席是停摆还是降级
[10 五式]：限定多提供方共存纪律　[11 事件]：旁路通道 → EP08
```

### 7.3 关联清单

| 关联 | 方向 | 性质 | 出处 |
|---|---|---|---|
| 交出 | 定义 → 键 | `super(ctx,'shell')` 把键注册进服务表 | `shell/src/index.ts:64-66` |
| 规定形状 | 定义 → 提供方 | 抽象方法 + 词汇类型，提供方一继承即领契约 | `shell/src/index.ts:30-32` |
| 占位 | 提供方 → 服务表 | 继承链末端类的构造完成注册（`super(ctx)`） | `bash-local:97,110` |
| 继承 | sandbox → local | 换提供方 = 换依赖面（inject 三个 vs 一个），契约不动 | `bash-sandbox:45-46` |
| 取用 | 消费方 → 键 | 只写 `ctx.shell.*`，实现类名零出现 | `tool-bash:251,320` |
| 名额裁判 | cordis → 提供方 | 第二个实现抛错；框架地基规则，不是 shell 包的守卫 | `reflect.ts:326` |
| 生命周期 | fiber → 所有插件 | inject 全齐才激活，缺任一停 `PENDING` | `fiber.ts:636-644` |
| 决定缺席语义 | 要法 → 行为 | `inject` 停摆 / `ctx.get` 降级，同一文件正反对照 | `tool-bash:36` vs `:592` |
| 限定共存 | 形态 → 多提供方 | 五式各管一种纪律，形态在发布时选定 | `FACTS.md` 表 B |

### 7.4 三条刻意不存在的关系（负空间）

1. **消费方 ↛ 提供方**：运行期依赖里没有对方的名字——定义包只作 peer，`bash-local` 只在 devDependencies（`tool-bash/package.json:36,49-51,60`）。这是"是缝不是焊"的 manifest 级证据。
2. **提供方 ↛ 消费方**：服务表不记"谁在用"。`cordis_inspect` 实测连 provider/consumer 归属都拿不到（`demo/receipts-s2/E01-inspect/receipts.md`），三方关系全靠 manifest + 源码钉，运行时不集中登记。
3. **定义 ↛ 实现**：`dsh-shell` 不 import 任何 `bash-local`/`bash-sandbox`；三角色物理上就在三个包里。定义只交付"键 + 形状 + 名额"，剩下的交给运行时。

> 收拢成一句：正向关联全部只经过**键**这一个符号（交出、占位、取用都压在 `'shell'` 上）；负向关联则是三方互不 import。一正一负，"换掉一端、另一端不动"才成立。

---

## 八、定义 Service Definition · 详细解析

### 8.0 一句话定位

**定义是一个会自己占位的空壳**：占位靠 `super`，形状靠 `declare` + 抽象方法，语义靠注释。它做三件事——**占键、定形状、写语义**——唯独不干活。

三角色里只有它被两边同时认识，但它"被认识"的方式是**只提供符号**，不提供实现。

### 8.1 解剖：`packages/shell/shell/src/index.ts`（全文 96 行）

| 区间 | 内容 | 作用 |
|---|---|---|
| `:1-7` | 模块头 JSDoc | 先划所有权边界：**任务语义不在这里**（job id、归属、轮询归 `dsh-jobs`），执行器与会话解耦 |
| `:8-28` | imports / exports | 词汇类型来自别的 seam（`dsh-sandbox`、`dsh-subprocess`）；`DSH_ENV_PREFIX` 是**运行期值**的转出 |
| `:30-34` | `declare module` + `interface Context` | **编译期那一半**：声明合并，让 `ctx.shell` 有类型 |
| `:36-63` | 类文档注释 | **语义那一半**：`result()` 只在基础设施故障时 reject 等四条实现纪律 |
| `:64-67` | `abstract class ShellExecutor extends Service` + `super(ctx,'shell')` | **运行期那一半**：占位 |
| `:74-76` | `get sandboxMode()` 返回 `undefined` | 唯一的默认实现，作为可选覆写点 |
| `:84` `:93` | `abstract resolve` / `abstract execute` | 抽象方法只有**两个**——这是全部形状 |
| `:96` | `export default ShellExecutor` | 包入口 |

### 8.2 编译期那一半：不能省的 `declare module`

```ts
declare module '@deepseek-ai/cordis' {
  interface Context { shell: ShellExecutor }
}
```

这是 TypeScript 的**声明合并**：往 cordis 的 `Context` 接口里补一个成员。起作用三处——`ctx.shell` 有类型；`inject: ['shell']` 能被 `keyof Context` 类型约束住；编辑器能补全。

**关键：它不产生任何运行期代码。** `declare` 与 `interface` 编译后全部擦除。

反过来，只有运行期类没有这行：`ctx.shell` 在 TS 里直接报错 "Property 'shell' does not exist"，只能 `(ctx as any).shell`——能跑，但整条注入链的类型检查全废。所以词表那句话说得狠：**两半缺一不可**。

### 8.3 运行期那一半：`super(ctx,'shell')` 到底做了什么

先看硬约束：**必须 `extends Service`**。服务表只认 `Service` 构造函数里的 `provide()`；不继承，就没有键，也没有名额。

`super(ctx,'shell')` 进到 `vendor/cordis/src/service.ts:45-62`，四步：

1. `name ??= this.constructor['provide']` —— 名字可由静态字段给，本类选择显式传参；
2. 若类带 `[Service.invoke]`，返回一个 **callable**（`ctx.logger(...)` 那种可调用服务）；`ShellExecutor` 没有，所以是普通对象；
3. 写 `self.ctx`、`self.name`、挂 tracker（用于上下文追踪）；
4. `this.ctx.reflect.provide(name, self, this[symbols.check])` —— **真正的注册**。

所以"定义拥有 `ctx.shell`"这句中文，物理上就是**一行 `super(ctx,'shell')`**。

### 8.4 `provide()` 内部：名额是怎么被占住的

`vendor/cordis/src/reflect.ts:314-352`：

| 步骤 | 代码意图 |
|---|---|
| 声明属性 | `props[name] = { type: 'service' }` —— 让 `'shell' in ctx` 为真、让 Proxy 的 `has` 陷阱有答案 |
| 取隔离符号 | `ctx[root][isolate][name] ??= Symbol(name)` —— 每个服务名一个符号，`store` 以符号为键 |
| 冲突检查 | 已有占位 → `throw new Error(\`service "${name}" has been registered at <${…}>\`)` |
| 落库 | 存 `Impl { uid, name, value, ctx, check, isolate, dependents }` |
| 挂到 fiber | `fiber.provisions.add(impl)`；fiber 已 ACTIVE 则 `notify([name])` 唤醒等待者 |
| 返回 disposer | 删除 → 通知 → 等所有 dependents 卸载完 → 从 provisions 摘除 |

顺带一个细节：`provide` 的第三个参数是 `check`（可用性谓词），cordis 支持它。但 **DSH 全仓没有用** `Service.check`——空缺一律用 `inject` / `ctx.get` 表达，不用谓词。这一点说明框架留的口子不等于产品的选择。

### 8.5 一处必须精确：不是"一个上下文一格"，是"一个隔离作用域一格"

`store` 的键是**隔离符号**，不是名字。而 `ctx.isolate('shell')` 会给子树换一个新符号（`context.ts:126-130`），于是：

- 子树可以**拥有自己的 shell**，父作用域完全不受影响；
- `locate()` 沿隔离表向上走，遇到重新隔离就停（`reflect.ts:147-169`）。

所以 F3 那句"一个上下文，这个位置只容一个实现"方向对、精度不够。精确说法是：**一个隔离作用域一格；跨作用域可以各有一份**。抛错文案里的 `at <fiber.name>` 也正说明框架关心的是"谁占了这一格"，不是"全局只能有一个 shell"。

这解释了为什么测试能这么写：`new Context()` 里装一个 `StubExecutor`，同进程另一个 `Context` 里再装一个，互不干扰（`packages/shell/shell/tests/service.spec.ts:83-87`）。

### 8.6 定义承担的第三件事：语义契约（类型表达不了）

抽象方法只有两个：

```ts
abstract resolve(request: ShellExecRequest): ShellExecSpec   // :84
abstract execute(spec: ShellExecSpec): Promise<ShellExecution> // :93
```

但真正重的契约在 `:36-63` 的注释里，而且这些**没有任何类型能表达**：

- `result()` 只对基础设施故障 reject；非零退出、超时杀、中止杀都**正常 resolve**，带 `timedOut`/`aborted` 首因；
- `done` 在进程关闭时结算，**永不 reject**；spawn 失败以 `killed` 结算；
- `readOutput()` 是增量的，连续读不重复；
- `onExpiry: 'none'` 不设死线，`'kill'` 到期杀。

所以定义的完整性 = **类型面 + 类面 + 文档面**，三者缺一个，提供方就会各写各的。这也是为什么"定义"不好写：抽象方法两个，但纪律一页。

### 8.7 定义的依赖面：只依赖别的定义，绝不依赖自己的实现

`packages/shell/shell/package.json` 的 `peerDependencies` 只有三个：`dsh-subprocess`、`dsh-sandbox`、`cordis`——**没有任何 bash 提供方**。

而 `types.ts:9-15` 明确写着：词汇（`SandboxMode`、`CollectedOutput`）由 sandbox / subprocess seam 拥有，这里只是转出，"so bash consumers keep one import root"。

两个结论：

1. 定义可以依赖**其他定义**（借词汇），这不是违规；
2. 但它连自己三角色里的提供方都不认识——**这是接缝成立的前提**。

顺带纠正一个常见误记：`tool-bash:29` 从 `dsh-shell` import 的 `DSH_ENV_PREFIX` 是**运行期值**（`shell/src/index.ts:12` 转出）。所以"消费方只 import 类型"这句话是错的。

### 8.8 反向验证：一个最小提供方长什么样

`service.spec.ts:14-58` 的 `StubExecutor` 只做两件事：实现 `resolve`（补默认值）、实现 `execute`（返回一个手搓的进程句柄）。就这么多，`ctx.plugin(StubExecutor)` 之后 `ctx.shell` 就能用。

测试注释点破了设计意图：

> The seam is TASK-FREE (execute returns a live handle; task semantics live in `ctx.jobs`), so this stub is all an implementation owes the abstract class.

**这是衡量定义质量的尺子**：如果一个"定义"要求提供方写十个方法、搞一堆初始化、注册一堆钩子，那它就不是接缝，是框架——提供方成了给框架打杂的。

### 8.9 什么样的定义算合格（六条自检）

| # | 检查 | 不合格的样子 |
|---|---|---|
| 1 | 是**类**不是 `interface`，且 `extends Service` | `interface ShellService`——编译后消失，运行期无处可取 |
| 2 | 构造里 `super(ctx, name)` 显式给名字（或 `static provide`） | 忘了 super → 没有键，`ctx.shell` 永远抛 "without inject" |
| 3 | 有 `declare module` 声明合并 | 能跑没类型，靠 `as any` 活着 |
| 4 | 不 import 任何**提供方** | import 了 → 定义与实现同生共死，名额永远只有一个真身 |
| 5 | 抽象方法少（≤2–3），语义写进注释并有测试钉住 | 抽象方法一屏 → 提供方变成填空机器 |
| 6 | 该给默认值的地方用具体方法/getter，留覆写点 | 全是抽象 → 每个提供方重复写同样的默认逻辑 |

### 8.10 三种反例

1. **`interface` 当定义** → 没有运行期占位者，`ctx` 里取不到东西；
2. **具体类当定义** → 提供方只能继承具体实现，那不叫"换"，叫"改"（沙箱执行器继承本地执行器就是这类结构，但它继承的是**提供方**，定义仍是抽象类，层级没乱）；
3. **定义里 import 实现** → 定义被实现绑架，接缝退化成"一个类加几个子类"。

### 8.11 收

定义是三角色里唯一**不干活**的那个，却承担了最重的三样东西：**唯一的共同语言（键）、唯一的形状（抽象类）、唯一的纪律（注释）**。它把自己做成空壳，是为了让另外两个角色可以互不相识。

---

## 九、怎么理解"编译期"和"运行期"

### 9.0 一句话

**同一个程序的两个时刻：造它的时刻，和它干活的时刻。** TypeScript 的特殊之处只有一个——**有些东西只在前一个时刻存在，后一个时刻它已经不存在了**。

### 9.1 看得见的证据：一份源码，两个产物

本机就摆着，不用想象：

| 文件 | 行数 | 谁读它 | 什么时候 |
|---|---|---|---|
| `packages/shell/shell/src/index.ts` | 96 | 人 | — |
| `packages/shell/shell/lib/index.js` | 95 | Node | **运行期** |
| `packages/shell/shell/lib/types/index.d.ts` | 71 | 类型检查器（tsc / 编辑器） | **别人的编译期** |

`tsconfig.base.json:9` 的 `"declaration": true` 就是"顺手再产出一份只有类型的说明书"。

### 9.2 铁证：同一份源码，四样东西的不同命运

拿第 8 节解剖过的那 96 行去对照产物：

| 源码里的东西 | 在 `lib/index.js`（真正跑的）里 | 结论 |
|---|---|---|
| `declare module '@deepseek-ai/cordis' { interface Context { shell } }` | **彻底消失**（`grep -c "interface Context"` 为 0） | 编译期专属 |
| `abstract resolve(...)` / `abstract execute(...)` | **彻底消失**（抽象方法没有函数体，天然不产生代码） | 编译期专属 |
| `super(ctx, "shell")` | **原样保留** | 运行期专属（占位就靠它） |
| `get sandboxMode()` | 变成 `get sandboxMode() {}`，返回 `undefined` | 有实现的方法会保留，只是把声明部分剥掉 |

`lib/index.js` 的结尾只有这四行东西还活着：

```js
var ShellExecutor = class extends Service {
  constructor(ctx) { super(ctx, "shell") }
  get sandboxMode() {}
};
export { DSH_ENV_PREFIX, ShellExecutor, ShellExecutor as default, parseExitStatus };
```

**声明全没了，占位还在。** 这就是"编译期/运行期"在 DSH 里的具体含义——不是抽象概念。

### 9.3 其实是三段，不是两段

DSH 这种插件系统里，"运行期"内部还要再切一刀：

| 阶段 | 谁在动 | 干什么 | 出错的典型长相 |
|---|---|---|---|
| **① 编译期** | tsc / tsdown | 类型检查 → 擦除类型 → 产出 `index.js` + `index.d.ts` | `pnpm typecheck` 报红，程序根本没跑 |
| **② 装配期** | cordis 装载插件 | 模块求值、`super` 占位、fiber 进 `PENDING`/`ACTIVE` | `service "shell" has been registered`；插件停在 `PENDING` |
| **③ 使用期** | 你的请求 | `ctx.shell.execute(...)` 真去跑命令 | `cannot get property "shell" without inject`；命令超时 |

分这一刀很值：**接缝的"名额"是装配期的事，"能不能用"是使用期的事**。`PENDING` 属于 ②，`unavailable` 属于 ③——这解释了 F5 那两种缺席为什么不一样。

### 9.4 为什么 TS 让人特别容易绕进去：同名不同命

| 写法 | 编译期 | 运行期 | 备注 |
|---|---|---|---|
| `interface X {}` | ✅ 存在 | ❌ 消失 | 纯说明书 |
| `type X = ...` | ✅ 存在 | ❌ 消失 | 纯别名 |
| `as any` / `<T>` / `!` | ✅ 起作用 | ❌ 消失 | 只是让检查器闭嘴 |
| `class X {}` | ✅ 是类型 | ✅ **是值**（构造器） | 两边都活，所以它才能占位 |
| `const inject = ['shell']` | ✅ 字面量类型参与检查 | ✅ 是个真数组 | 一个东西喂两边 |

最后两行是接缝成立的物理基础：

- **`class` 两边都在** → 所以"定义"必须是类：它既给类型，又能"造出一个会占位的对象"。
- **`inject` 两边都在** → 所以它既能被 `keyof Context` 校验（拼错 `'shel'` 编译期就红），又能在运行期被 fiber 读成数组去等依赖。

`tool-bash/src/index.ts:36` 那行 `export const inject = ['tools','shell','systemPrompt','shellEnv','workingDirectory']`，就是这个双面性的样板。

### 9.5 三条判据：这东西属于哪一边

1. **它会不会出现在 `lib/index.js` 里？** 不会 → 编译期。
2. **它出错时报在什么时候？** 跑 `pnpm typecheck` 就红 → 编译期；请求进来才炸 → 运行期。
3. **能不能用 `as any` 绕过去？** 能 → 编译期；绕不过 → 运行期。

第 3 条最锋利：**`as any` 骗得过编译器，骗不过 `undefined`。**

### 9.6 为什么接缝非要有这两半

| 只有编译期（比如只写 `interface`） | 只有运行期（比如只写 `class` 不 `declare`） |
|---|---|
| `ctx.shell` 是 `any`，拼成 `ctx.shel` 也不报错 | 能跑，但编辑器里 `ctx.shell` 标红，只能 `as any` 活着 |
| 运行时 `ctx` 里那一格是空的 → 取就抛 | 类型安全全靠人肉记忆，重构必炸 |
| **写得出，取不出** | **取得出，写不对** |

一句话：**编译期保证"写得对"，运行期保证"取得出"。** 接缝的定义同时干这两件事，所以它必须是"类 + 声明"两半，而不是一个 `interface` 或一个普通类。

### 9.7 三个常见误判

1. **"编译期 = 编译型语言才有"** —— 错。JS 是解释执行，但打包/转译/类型检查那一跳仍然是"编译期"。DSH 的 `pnpm build` 就是这一跳。
2. **"类型错误在运行时也会出现"** —— 不会。类型在运行时不存在，所以"类型错误"这个词本身就到不了运行期。反过来，`undefined is not a function` 永远不是类型能保证的，只能运行时抓。
3. **"编译期能检查依赖是否满足"** —— 不能。`inject: ['shell']` 的**名字**能被类型约束住，但**shell 到底有没有被提供**，只有装配期知道。这就是为什么需要 `PENDING` 这个状态——它是"编译期无法回答、运行期正在等"的那一格。

### 9.8 一张图

```
  src/index.ts  (96 行，人写的)
        │
        │  ① 编译期：类型检查 + 擦除类型
        ├──────────────▶ lib/types/index.d.ts  (71 行 · 只给检查器读，永不执行)
        │                  ↳ 这里是 declare module / interface / abstract 签名
        │
        └──────────────▶ lib/index.js          (95 行 · Node 真跑)
                           ↳ 这里是 class / super(ctx,"shell") / get sandboxMode(){}
        │
        │  ② 装配期：cordis 装载 → super 占位 → fiber 状态机
        ▼
   ctx 里多了一格：'shell' → ShellExecutor 实例   (占住了)
        │
        │  ③ 使用期：ctx.shell.execute(...)
        ▼
   真去 fork 一个进程，跑命令，返回句柄
```

### 9.9 收

**编译期是"能不能写"，运行期是"有没有"。** 接缝把这两件事分别压在两半上：前者给你形状（类型面），后者给你位置（占位面）。少一半，接缝就塌成一侧——要么写得出取不出，要么取得出写不对。

---

## 十、`super(ctx,'shell')` 里的 `'shell'` 为什么叫 shell

### 10.0 先分清两个名字

同一个定义上有两个名字，分工不同，最容易被混成一个问题：

| | `ShellExecutor` | `'shell'` |
|---|---|---|
| 是什么 | **类型名** | **键名** |
| 给谁看 | 人、编译器 | 运行时、消费方 |
| 回答 | "这是什么" | "它叫什么、怎么取" |
| 出现在 | `extends` / 类型标注 | `super()` / `inject` / `ctx.shell` |

`super(ctx,'shell')` 用的是**键名**。类名可以改（只要同步引用），键名一改就是跨包破坏。

### 10.1 为什么不是 `bash`：同一个键下面有四个实现

| 角色 | 实现 | 出处 |
|---|---|---|
| bash | `LocalBashExecutor`、`SandboxBashExecutor` | `bash-local:97`、`bash-sandbox:45` |
| pwsh | `PwshLocalExecutor`、`SandboxPwshExecutor` | `pwsh-local:123`、`pwsh-sandbox:52` |

两个 pwsh 类**继承的是同一个 `ShellExecutor`**（`pwsh-local:123`），而 `tool-pwsh` 消费的也是 `ctx.shell`（`tool-pwsh:2-5`，注释原文："PowerShell Consumer of the `ctx.shell` capability seam"）。

如果键叫 `bash`，Windows 那套就得另开一个键，一条接缝裂成两条，"换执行器不改工具"立刻只剩一半。

### 10.2 为什么不是 `executor` / `subprocess` / `sandbox`：邻居已经把名字占了

同一个子系统里四个邻居，各管一层：

| 键 | 管什么 |
|---|---|
| `ctx.subprocess` | 起进程（spawn/kill/流） |
| `ctx.sandbox` | 策略（能不能做、做到什么程度） |
| `ctx.shell` | **用某种 shell 解释器执行一条命令** |
| `ctx.terminals` | 交互式终端会话 |

`executor` 是**角色后缀**（"谁执行"），不是能力名；能力名应该是"执行什么"——`shell`。

### 10.3 命名惯例有数据支撑

扫 `packages/*/*/src/index.ts`：

- **100 处** `super(ctx,'…')`，**全部是字符串字面量**，0 处用 cordis 支持的 `static provide`；
- 键名一律是**裸能力名词**，不带 `Service` / `Executor` / `Provider` 后缀（121 个键里只有 `pluginManager`、`mcpManager` 两个带 Manager）；
- 类名才是"能力 + 角色后缀"：`ToolsService`、`ShellExecutor`、`SandboxProvider`。

所以 `shell` 不是特例，是这条惯例的正中间。

### 10.4 为什么必须是字符串，不能是 Symbol 或常量

四个理由，一个比一个硬：

1. **声明合并要字符串属性名**：`interface Context { shell: ShellExecutor }` 只有字符串键才能让 `ctx.shell` 成立；Symbol 键写不进这个便捷形状。
2. **`inject` 是字符串数组**：`inject: ['tools','shell',…]`（`tool-bash:36`），要能进配置、能进清单。
3. **文档表就是扫这一行生成的**：`scripts/cordis-walk.ts:63` 的 `contextKeyMap()` 专门遍历 `declare module '@deepseek-ai/cordis'` 里 `Context` 的每个 `key: Type` 属性。EP07 第 1 帧那张 121 行的能力表、那组 `64 / 36 / 20 / 1` 数字，源头就是 `shell:` 这个字符串——**键名写不出来，表就生成不出来**。
4. **可搜索**：`grep "ctx.shell"` 能找出所有消费点；Symbol 在源码里看不见。

### 10.5 代价：同一个字符串写两遍

`'shell'` 必然出现两次——`declare module` 里一次（给类型）、`super(ctx,'shell')` 里一次（给运行时）。这两处没有编译期强制同步的机制，只能靠约定 + 测试（`service.spec.ts:83-87` 用正则断言报错文案，间接钉住了名字）。

改名的成本：所有 `ctx.shell` 消费点 + 所有 `inject: ['shell']` + 文档生成 + 配置。**所以键名一旦发布就是公开 API，起名前要当回事。**

### 10.6 给新 seam 起键名的四条

1. 用**能力名**，不用实现名：`shell` ✓ / `bash` ✗
2. **不带角色后缀**：`shell` ✓ / `shellExecutor` ✗
3. 与邻居**不重叠**：`subprocess`、`sandbox` 已占，别抢
4. 消费方打起来要短：`ctx.shell.execute(...)` 顺，`ctx.shellExecutorService.execute(...)` 不顺

### 10.7 收

`super(ctx,'shell')` 里的 shell 不是"The shell"，是"**这一格叫 shell**"。名字越像能力、越不像实现，这条缝能换的东西就越多——`shell` 这个名字本身，就是"允许 bash 也允许 pwsh"的一纸声明。

---

## 十一、怎么理解 `ctx`

### 11.0 一句话

**ctx 是"当前这个插件能看见的世界"，也是它在这个世界里的生命周期锚。** 它是个**按需解析器**，不是装满服务的容器。

### 11.1 它是个 Proxy：读属性 = 发一次请求

`vendor/cordis/src/context.ts:76`：

```ts
const self = new Proxy<this>(this, ReflectService.handler)
```

所以 `ctx.shell` 不是"取一个字段"，而是"**问一次：我能拿到 shell 吗**"。同一个表达式，在有的插件里返回值，在有的插件里抛错——取决于问的人是谁。

### 11.2 一次 `ctx.shell` 到底走了哪几步

`reflect.ts:176-212` 的 get 陷阱，三条路：

1. **特殊属性**（symbol、`prototype`/`then`、数字串、`_` 开头）→ 直通目标对象；
2. **自己身上有**（`events`/`logger`/`reflect`/`registry`/`extend`…）→ 直通；
3. **其余进解析**：
   - 属性表里是 `accessor`（`ctx.on`、`ctx.get` 这类混入方法）→ 调它的 get；
   - 否则 `locate(defSite, 'shell')`：沿 fiber 链向上走，看每层 fiber 的 `provisions`（自己提供的）、`committed`（已提交可见的）、`inject`（声明要的）；
   - 找到 → 返回 `impl.value`；
   - 找不到 → **`throw 'cannot get property "shell" without inject'`**。

注意报错文案：不是 "not found"，是 "**without inject**"。**这个 get 陷阱本身就是 inject 检查器。**

### 11.3 ctx 是分层的，不是全局单例

- 每个插件拿到的是**自己的 ctx**（fiber 的 ctx），靠原型链继承父 ctx；
- `locate()` 沿 `fiber.parent.fiber` 向上走 → "谁能看见谁"由层级决定；
- `Context <fiber.name>` 就是这个 ctx 的自报家门（`context.ts:88-90`）。

所以同一句 `ctx.shell`，在不同插件里解析到的东西可能不同——这不是 bug，是作用域。

### 11.4 三张表撑起"世界"

| 表 | 位置 | 存什么 |
|---|---|---|
| 隔离表 | `ctx[symbols.isolate]`：`name → symbol` | 每个名字在当前作用域里的标签 |
| 实现表 | `reflect.store`：`symbol → Impl` | 真正被提供的对象 |
| 属性表 | `reflect.props`：`name → {type:'service'\|'accessor'}` | 这名字是服务还是计算属性 |

`ctx.shell` 的解析其实是**两跳**：`名字 →（隔离表）→ 符号 →（实现表）→ 对象`。这也是为什么"一个隔离作用域一格"，而不是"全局一格"。

### 11.5 ctx 也是生命周期锚

- `super(ctx,'shell')` 把实现挂到**这个 ctx 的 fiber** 上（`provide()` 内部走 `fiber.effect`）；
- 插件卸载 → 服务自动摘掉 → 依赖它的插件退回 `PENDING`；
- `ctx.effect(() => …)` 是通用的"跟着我一起清理"。

**谁提供、谁消费、谁清理，都以 ctx 为单位。** 这比"服务查找器"重得多——它是作用域对象。

### 11.6 两种读法，两条路

| 写法 | 走哪条路 | 缺了怎样 |
|---|---|---|
| `ctx.shell` | proxy → `locate()` → 要求 `inject` 声明 | 直接 throw `without inject` |
| `ctx.get('shell')` | 直接查实现表（`_getImpl`），不看 `inject` | 返回 `undefined`；`strict=true` 时还要求提供方 fiber 处于 `ACTIVE` |

（`reflect.ts:269-279`）

### 11.7 实测：`isolate` 让 ctx 能"局部改写世界"

用 vendored cordis 跑六行探针（真实代码，非示意）：

```
root  .get      -> root-impl
root  .demo.tag -> root-impl
child .get      -> child-impl
child .demo.tag -> child-impl
root  .demo.tag -> root-impl
```

`const child = root.isolate('demo')` 之后，**同一个键在两个作用域里各有实现、同时存在、互不干扰**。这就是"一个隔离作用域一格"的实证，也让上一轮那句"不是全局只有一个 shell"落地了。

### 11.8 为什么非要用 ctx，不能直接 import

ctx 是三角色唯一共享的东西。如果它是具体类或具体模块，它就是焊点。

它把"名字 → 实现"的绑定**推迟到装配期**：

- 定义只交出名字；
- 提供方在装配期占位；
- 消费方在使用期按名字取。

**ctx 就是那条接缝线在运行时的化身。**

### 11.9 类比

**工作证 + 前台。** 前台不生产任何东西；你拿工作证去问"我要用 shell"，它按你的权限（`inject`）和所在楼层（隔离作用域）接通，或者拒绝（`without inject`）。

### 11.10 四个常见误读

1. **不是全局单例** —— 每个插件一个，继承父级；
2. **不是 DI 容器的公开 API** —— 没有"列出所有服务"的方法；`store` 是内部结构，枚举要走 inspect provider（EP07 里 `Service.listService` 那条）；
3. **`ctx.shell` 不是属性** —— 每次读都过一次陷阱；便宜但不是零成本，热循环里可以存局部变量；
4. **ctx 不只管服务** —— 事件（`ctx.on`/`emit`/`waterfall`）、生命周期（`ctx.effect`）、插件装载（`ctx.plugin`/`ctx.inject`）都从它走，而且**全是 mixin 转发**（`reflect.ts:254-257` 的 `mixin('events', [...])` 等四行），所以 ctx 表面上的方法比 `Context` 类里写的多得多。

### 11.11 一张图

```
      你的插件（拥有自己的 ctx）
              │
              │  ctx.shell
              ▼
      ┌───────────────────┐
      │ Proxy get 陷阱     │  "我能拿 shell 吗？"
      └─────────┬─────────┘
                │ locate() 沿 fiber 链向上
      ┌─────────┴──────────┐
未声明 inject             声明了
      │                    │
      ▼                    ▼
throw "without inject"   impl.value（真正的执行器）

  ctx.get('shell') ──▶ 直接查实现表 ──▶ 有就给，没有 undefined
```

### 11.12 收

ctx 不是"服务的集合"，是"**你和这个系统的接口**"：它决定你能看见谁（层级）、能要什么（`inject`）、拿到谁（隔离表）、以及你走后留下什么（生命周期）。

## 十二、为什么用"位置"这个词

> 应"为什么用位置"而作。EP07 的标题式说法是"一个能力、三个位置"，EP07.1 才补定义。
> **先说结论：「位置」不是源码词汇。** `grep -rn "position" vendor/cordis/src/` 只命中
> `utils.ts:293` 那句注释里 "error composition" 的子串，真正的词零次。这是教学词——
> 但选它有硬理由，不是随手起的。

### 12.1 源码里有一个变量没有名字

`reflect.ts:273-278`，一次 `ctx.get` 的解析只有三行：

```ts
_getImpl(name: string, strict = true) {
  const key = this.ctx[symbols.isolate][name]   // ① 名字 → 标签
  const impl = key && this.store[key]            // ② 标签 → 实现
  ...
}
```

拆开看，三样东西各有名字，只有中间那一层没有：

| 源码 | 是什么 | 有名字吗 | 我管它叫 |
|---|---|---|---|
| `name` | 键名 | ✅ 有，`'shell'` | 名字 |
| `ctx[symbols.isolate]` | 当前上下文所在的那条隔离链 | ❌ 没有 | **位置** |
| `store[key]` | 标签对应的那一个实现 | ✅ 有，`impl` | 格 |

名字是"叫什么"，格是"谁占着"，中间那个"**在哪条链上查**"没有词。教科书叫 scope，
但这一集里"作用域"已经有专指（F5 的"隔离作用域"），而且它指的不是同一件事——见 12.2。

### 12.2 为什么不用「作用域」

作用域是**规则的名称**，位置是**主体的名称**。

这一集的主角不是规则，是"同一个名字，在谁手里不一样"——问的是**谁**，不是**什么规则**。
中文里"位置"可以指人（"从你的位置上看得见"），"作用域"不能。旁白要能说"换个位置就换一份"；
说"换个作用域"，立刻变成术语，观众还得先学作用域。

### 12.3 三个候选词，各自的硬伤

| 候选 | 反证 |
|---|---|
| 名字 | 名字不变，结果也能变。探针 `[3] root-impl ｜ child-impl` 是**同一个** `demo`，两处取值不同——名字解释不了这个差，位置可以 |
| 地址 | 地址隐含"一个地址一个东西"，但位置随时间变：fiber `PENDING` 时 `get` 拿不到，`ACTIVE` 才给（`reflect.ts:277` 的 strict 过滤）；编译期这一副面孔根本没有地址 |
| 角色 | 角色是"干什么"（执行命令），位置是"在哪"。`PwshLocalExecutor` 与 `BashLocalExecutor` 都挂在 `'shell'` 这一格上，角色不同；两个 bash 实现角色相同、位置不同。两者正交，不能互换 |

### 12.4 一个词盖住三副面孔的判据

用"位置"能对三个阶段问同一个问题：**这个位置，由什么决定？**

| 阶段 | 位置的物理形态 | 怎么改它 | 现场观测 |
|---|---|---|---|
| 编译期 | 类型声明里的成员位（`declare module 'cordis'`） | 加/删一行声明 | `grep -c "interface Context" lib/index.js` → `0` |
| 装配期 | `store` 的键（先经 `isolate` 表映射） | `super(ctx, name)`；`ctx.isolate(name)` 换 label | 第二次注册抛 `has been registered at <…>`（`reflect.ts:326`） |
| 使用期 | proxy 查找的**起点**（当前 fiber） | 换一个 ctx（换插件、换子上下文） | 没 inject 抛 `cannot get property`；`get` 给 `undefined` |

换成"名字"，表里第二列会全部塌成"名字的形态"，解释力反而下降——因为名字在三个阶段
**是同一个字符串**，变的从来不是它。

### 12.5 「位置」和「格」是两件事，F5 的修正就靠这个

| 词 | 回答 | 载体 | 类比 |
|---|---|---|---|
| 位置 | 在哪条链上查 | `ctx[symbols.isolate]` 原型链的一个节点 | 坐标 |
| 格 | 那个位置上谁占着 | `store[key]` 的一个条目 | 坑位 |

EP07 原来那句"一个上下文，这个位置只容一个实现"把两个词混成了一个：`isolate` 造的是**新位置**
（`context.ts:126`，用 `Object.create` 长出一条影子链，只覆盖指定 name 的 label），不是新格；
新位置上可以再注册一个同名实现，于是"一格一个实现"才对——**格属于位置，位置换了格就换了**。

### 12.6 这个词的两个风险（都得在用法上挡掉）

1. **撞 UI 的"位置"**。这一集满屏是排版术语，观众听到"位置"可能先想 `position: absolute`。
   挡法：脚本里首次出现连打三句（"位置，到底是什么"/"它给了图，没给位置本身"/"位置就是名字"），
   先把词钉在语义上；画面英文只给 `compile time` / `composition time` / `call time`，
   **从不把 `position` 当标识符上屏**——它确实不是源码里的名字。
2. **听起来是静态坐标，实际解析是动态的**。位置的载体是静态的（isolate 链），但位置的**取值**
   每读一次走一遍 `locate()`。所以严格说，"位置"是查找起点，不是 GPS 坐标。被追问时的准确答法：
   "链是静的，站在链上去哪一步是每次现算的。"

### 12.7 收

「位置」不是源码的术语，是**给那个没名字的变量起的名字**。判它合不合格只有一条：
换掉它，还能不能一句话解释"同一个 `'shell'`，为什么在你手里是这个、在我手里是那个"。
换成名字、地址、角色，都解释不了；位置可以。
