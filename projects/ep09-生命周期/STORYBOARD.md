# STORYBOARD — 拆开 DSH · EP09《生命周期》

每帧：画面在讲什么 · 屏幕上出现什么 · 事实出处。屏上文字以 `CONTENT.md` 为准，这里只记版式与揭示顺序。
帧内时间码注释写的是**帧内本地时间**（与 `generated/voice_takes.json` 的句子起点一致），G8 会核；
初稿时点为设计值，`make captions` 后按实测校准。

## 视觉总纲

- Substrate：墨底、暖白、1px 发丝线；每帧只有一个蓝焦点（DeepSeek 蓝 `#4D6BFE`）。
- 帧类型：F1 断言开场、F2 签单图、F3 逆序时间线、F4 状态机与连锁、F5 对照实验账本（本集戏肉）、
  F6 双面人分栏、F7 三栏读法、F8 电池替换、F9 三步流程、F10 收束。
- 新图形（S2 视觉词汇）：**disposer 逆序时间线**（弧 A 之三）——登记从左往右铺、拆卸从右往左收。
- 动效只做揭示：说到哪个词才放出哪个元素；进度发丝线覆盖整帧。

### F1 改一条，拆一遍

- 画面：左上标题；中部一条水平发丝线代表插件树，线中一枚节点被「改一条配置」命中（唯一蓝），
  节点上方浮现「重新挂载」；下方预告两行小字：裸 timer 与三份回调（灰，不动用蓝）。
- 揭示：0.00 标题与副标；~3.5 命中节点；~7.5 「拆不干净」行；~12 setInterval + 预告；~15 引用。
- 出处：`vendor/cordis/src/fiber.ts:177-184`（六态）；`demo/receipts-s2/E03-lifecycle/leak-probe.txt`。

### F2 领资源，签归还单

- 画面：中央一张「归还单」卡片轮廓（1px 方框）：上半写 effect（副作用单元），下半写 disposer（归还单），
  两者由一条竖发丝线连成**同一次登记的两端**；右侧竖排真代码行 `return this.ctx.fiber.effect(() => {`。
- 揭示：0.00 标题；~2 「一切注册都叫 effect」；~6 单片卡上下两半合拢；~10 「连事件监听器都是」+代码行；~15 「零清理代码」；~19 引用。
- 出处：`vendor/cordis/src/events.ts:269-273`。

### F3 正着建，倒着拆

- 画面：本集新图形——逆序时间线。上排 1·2·3·4 四格从左到右依次点亮（登记）；
  下排同四格从右到左依次熄灭并划除（拆卸）；中央代码行 `for (const disposable of disposables.splice(0).reverse()) {`（唯一蓝）。
- 揭示：0.00 标题；~2.5 上排点亮；~5 下排逆序熄灭；~8 代码行；~12 「异步并发」注；~15 「并进同一张单」；~17 引用。
- 出处：`vendor/cordis/src/fiber.ts:459`。

### F4 等着，不是坏了

- 画面：左半状态机路径：PENDING（灰点）→ LOADING → ACTIVE（实心点），PENDING 点旁注「不报错 · 不退出」；
  右半连锁图：systemPrompt →（inject）→ dsh-tools →（六个下游）→ agent-loop，缺一个整链变灰。
- 揭示：0.00 标题；~2 PENDING；~6 「从不运行」；~9 「在等」；~13 右半连锁 + 代码行；~19 「六个全停」；~22 引用两行。
- 出处：`packages/core/tools/src/index.ts:100`；`packages/core/agent-loop/src/index.ts:291`。

### F5 三轮对照（本集戏肉）

- 画面：账本式两行对照，模拟收据版式：行 A「裸 timer」→ 采样 `1 → 2 → 3`（数字逐轮跳变，红？不——用暖白渐次增行，
  三轮后三行并立）；行 B「ctx.effect」→ 采样 `1 → 1 → 1`（始终一行，每轮先闪一下「disposer 已兑现」）；
  底部第三段：`fiber state: PENDING` + 「没有一声报错」；右下收据路径。
- 揭示：0.00 标题 + 副标；~4 行 A 第一轮；~7 二轮 1→2；~9 三轮 1→3；~12 行 B 出现；~16 三轮始终 1；~19 「先兑现」；~22 PENDING 段；~25 引用。
- 出处：`demo/receipts-s2/E03-lifecycle/leak-probe.txt`（全部数字当场输出）。

### F6 一份配置，两个身份

- 画面：分栏双面人。左栏顶真代码 `export interface Config extends ProtocolConfig, ModelListingConfig {` 注「给编译器」；
  右栏真代码 `export const Config = z.object({` 注「给加载器」；两栏由同一枚名字 `Config` 的竖线劈开（唯一蓝）。
- 揭示：0.00 标题；~2 「导出两次」；~5 左栏；~8 右栏；~12 「类型·校验表」对照；~15 「普通对象冒充」；~18 FAILED 行；~21 引用。
- 出处：`packages/llm/llm-deepseek-api-key/src/config.ts:18-26`；`vendor/cordis/src/fiber.ts:80-91`。

### F7 三种读法

- 画面：三栏读法表：rawConfig / effectiveConfig / resolveConfig 各占一栏，栏首等宽词 + 栏中一句判据；
  effectiveConfig 栏下多一条底线注「卸载后仍可读 → 判活看 state」（唯一蓝在 state 上）。
- 揭示：0.00 标题；~2 第一栏；~6 第二栏 + 底线注；~11 「判活看 state」；~14 第三栏；~19 引用。
- 出处：`vendor/cordis/src/fiber.ts:669-702`。

### F8 换电池，不停机

- 画面：左半一枚电池轮廓（1px 方框），电池身上写 volatile；换值动作 = 电池内部格纹变化，
  外框不动（不重挂载）；右半真代码 `return { ...protocolOptions(config), apiKeyEnv: config.apiKeyEnv.get() }`。
- 揭示：0.00 标题；~2 电池 + volatile；~5 「只更新引用」；~9 「只在本操作内有效」（格纹变灰示意过期值）；~13 代码行；~17 「每次操作都重新读」；~19 引用。
- 出处：`packages/llm/llm-deepseek-api-key/src/config.ts:25,44`。

### F9 热替换没有魔法

- 画面：三步流程，纵向：① `this.ctx.registry.delete(plugin)`（删旧）→ ② `await Promise.all(fibers.map(({ fiber }) => fiber.await()))`（等兑现）
  → ③ `await reload(replacement, fibers, replacements, activated)`（装新）；步骤间 1px 箭头；
  右侧注「失败 → 回滚」；底部一行小字「HMR 自己 inject timer」+ PENDING（唯一蓝在第三步）。
- 揭示：0.00 标题；~3 第一步；~6 第二步；~9 第三步；~13 「回滚」；~16 反讽行；~21 引用。
- 出处：`packages/boot/hmr/src/index.ts:711-712,719,729,212`。

### F10 带走什么

- 画面：三行判据对应三段话（资源归谁管 / 是在等不是坏了 / 换电池不停机），收尾一行「语法课结业」
  列出三集名（接缝 · 事件 · 可逆）；右下 `NEXT · EP.10 编排栈`。
- 揭示：0.00 标题；~2 判据句；~6 三行；~13 结业行；~18 NEXT。
- 出处：无新事实，收束帧。

## 事实核对

| 屏幕 | 出处 |
|---|---|
| 六态与 PENDING 初始态 | `vendor/cordis/src/fiber.ts:177-184,222` |
| effect 契约与逆序实现 | `vendor/cordis/src/fiber.ts:431-446,459` |
| ctx.on 即 effect | `vendor/cordis/src/events.ts:269-273` |
| tools → systemPrompt 连锁 | `packages/core/tools/src/index.ts:100`；`packages/core/agent-loop/src/index.ts:291` |
| 三轮 1→2→3 / 1→1→1 / PENDING 无报错 | `demo/receipts-s2/E03-lifecycle/leak-probe.txt` |
| Config 双重身份 | `packages/llm/llm-deepseek-api-key/src/config.ts:18-26` |
| 校验失败 ValidationError | `vendor/cordis/src/fiber.ts:80-91` |
| 三态读法 | `vendor/cordis/src/fiber.ts:669-702` |
| volatile 声明与读取 | `packages/llm/llm-deepseek-api-key/src/config.ts:25,44` |
| HMR 三步 + 回滚 + 自己 inject timer | `packages/boot/hmr/src/index.ts:711-712,719,729,212` |
