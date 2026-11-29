# E07-1-position · 现场演示收据

> 采集：2026-11-28 22:4x–22:5x +0800 · DSH HEAD `d98f5d6851` · 机器：本机 Mac
> 用途：EP07.1 的 F2（擦除）、F3（占位抛错）、F4（两条路）、F5（隔离共存）四段现场画面的原始依据。
> 原则：这两份是**原始输出**，没有编辑、没有补录。上屏时可以直接贴，也可以只用其中一行。

## 收据 1 · 擦除证据（F2）

文件：`erasure.txt`

```
$ grep -c "interface Context" packages/shell/shell/lib/index.js
0

$ grep -n "declare module" packages/shell/shell/lib/types/index.d.ts
14:declare module '@deepseek-ai/cordis' {

$ grep -n "var ShellExecutor = class" packages/shell/shell/lib/index.js
83:var ShellExecutor = class extends Service {

$ grep -c "abstract resolve" packages/shell/shell/lib/index.js
0
```

**读法**：同一份源码编译出的两个产物——`lib/index.js`（Node 真跑）里，类型声明与抽象签名**一条都没有**；`lib/types/index.d.ts`（只给检查器）里，`declare module` 还在第 14 行。而类本身留在了 `lib/index.js:83`。**声明被擦掉，占位留下。**

## 收据 2 · 探针输出（F3 / F4 / F5）

文件：`probe-output.txt`
脚本：`episodes/ep07.1/probe/position-probe.ts`
命令：`npx tsx projects/dsh-anatomy/episodes/ep07.1/probe/position-probe.ts`（在 `yvideo` 仓库根）

```
[1] 第二个实现 → service "demo" has been registered at <Demo>
[2a] 未声明 inject 直接读 → cannot get property "demo" without inject
[2b] ctx.get 查表 → provided
[3] root 看到 → root-impl ｜ child 看到 → child-impl
```

| 行 | 证明什么 | 落在哪帧 |
|---|---|---|
| `[1]` | 一格只容一个实现；抛错文案来自框架（`reflect.ts:326`），不是 shell 包 | F3 |
| `[2a]` | 没有声明 `inject` 时，读属性**当场抛错** | F4 |
| `[2b]` | 同一上下文，`ctx.get` **绕过声明**拿到值 | F4 |
| `[3]` | 同一个名字在两个隔离作用域里**各有实现、共存** | F5 |

## 重跑注意

- 脚本用**相对路径**导入 `/Users/cyx/repo/deepseek-harness/vendor/cordis/src/index.ts`；两个仓库必须保持同级（本机是）。
- 首次运行 tsx 要编译 cordis 源码，可能等 30–90 s；**录屏前先预热一次**，否则现场会尬等。
- 服务名故意用 `demo`，不碰本机真装的 `bash-sandbox`——避免"占位冲突"和"本机装了什么"混为一谈。
- 若 DSH 版本变化导致文案改变，以**当场输出**为准，同步改 `FACTS.md` 与 `STORYBOARD.md`，不要拿旧截图。
