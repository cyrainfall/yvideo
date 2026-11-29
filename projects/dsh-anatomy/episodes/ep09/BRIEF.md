# BRIEF — ep09《生命周期》

- 语言：中文
- 时长目标：**3:50**（硬顶 4:30，系列硬顶 5:00）
- 语气：冷静、精确，像拆一台已经装好的机器；与 EP07–EP08 同一条轨
- 音色：短视频走心男青年解说（本机 Qwen3-TTS `127.0.0.1:8010` + `voice/短视频走心男青年解说.wav` 克隆，见 `doc/配音指导.md` §6.1）
- 这一集要讲清的一件事：**热重载没有魔法——它只是「把旧实例连本带利拆干净，再装新的」；拆得干净靠 effect 登记的每一份归还单**
- 本集必须说清的三点：
  1. 凡是经 Cordis API 建立的注册都是 effect（连 `ctx.on` 都是），卸载时逆序回卷；Cordis 管不到的资源（裸 timer / 连接 / watcher）必须 `ctx.effect()` 包起来交出 disposer——不包，重挂一轮就多一份回调
  2. 硬依赖写 `inject`，缺提供方就**静默停在 PENDING**：apply 从不运行、没有任何报错；`dsh-tools` 自己 inject `systemPrompt`，缺一个整条工具线全停
  3. Config 是双面人（TS 接口 + 运行时 schema，普通对象不行）且有三态（rawConfig 原文 / effectiveConfig 激活前 undefined、卸载后仍可读 / resolveConfig 只试算不落账）；每次操作都读的字段走 `.volatile()`，换值不重挂载，但读到的值只在本操作内有效
- 不做什么（防止跑偏）：
  - 不重讲三角色 / seam / 注册形态（EP07 的事），不重讲事件分发五模式（EP08 的事）；`ctx.on` 只作为「它也是 effect」的一个证据出现
  - 不讲 `isolate` / `intercept` / 服务定义细节（ch22 的深处，留白）
  - 不做示意图冒充真跑：1→2→3 vs 1→1→1 必须是当场终端输出
- 现场演示（已预跑通过，收据在 `demo/receipts-s2/E03-lifecycle/`）：
  1. 同一插件两种写法，`fiber.restart()` 重挂载三轮：裸 timer 采样 1 → 2 → 3，effect 版 1 → 1 → 1，且每轮 restart 前 disposer 先跑
  2. inject 一个没人提供的名字 → fiber 停在 PENDING，apply 从不运行，进程无任何报错
- 钩子：语法三集讲完了。镜头转向干活的——一个 agent 怎么变成一队 agent？→ 编排栈（EP10）
- 验收：`make verify` 全绿 · 抽帧复看 · `make listen` 复听清单逐条过

## 为什么需要这一集

EP07 讲了插件怎么互相看见，EP08 讲了它们怎么说话。但「一切皆插件」还有最后一块地基没讲：
**换**。改一行配置、保存一个文件、停用一个提供方，都会让插件卸载再重挂。
如果卸载会漏东西，这台机器每改一次就脏一分——热重载就没有存在的资格。

这一集把「凭什么不漏」拆到字段级：effect 是登记、disposer 是归还单、逆序是纪律、
PENDING 是在等而不是坏了、volatile 是不停机的换电池。讲完这一集，弧 A 的语法课结业，
EP10 开始下潜到编排栈的深水区。

## 与策划案的出入

- SERIES-S2-PLAN 答案链里的「`dsh-tools` 与 `dsh-system-prompt` 必须成对」核对后更精确：
  是 `dsh-tools` **自己** inject `systemPrompt`（`packages/core/tools/src/index.ts:100`），
  缺 system-prompt 时 tools 停 PENDING，连带 `agent-loop` 等六个下游全停。
- 演示触发方式定为 `fiber.restart()`（按当前配置先卸载再加载），与 `dsh-hmr`
  的 `registry.delete → await 卸载 → 加载新代码` 是同一条路径；旁白如实说明。
