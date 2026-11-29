# EP08 工作区归档 · 状态说明（2026-11-29 13:35 更新）

## 成片

- `projects/ep08-事件/renders/ep08.mp4`（系列副本 `renders/ep08-事件.mp4`）
- 1920×1080 · 30fps · H.264 + AAC 48k · **3:43.5**（223.500s）· 27.4 MB
- 渲染：2026-11-29 13:00，hyperframes 默认 5 workers，3m13.8s
- 10 帧 / 51 句 / 53 行字幕；时间轴 223.478s，成片实测偏差 +0.022s

## 这一集是什么

EP07 与 EP07.1 的收尾钩子是「插件不互相 import，那它们怎么听见彼此？」本集接住它：
**事件名先分区，发法再定权限。**

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 谁也不认识谁 | 不喊人，喊事件名 | 19.1s |
| 02 三种事件，寿命不同 | 会话 / Agent / 能力三域 | 29.1s |
| 03 为什么不直接调用 | 事件省掉 import 与认识对方 | 18.0s |
| 04 五种发法：旁听、扇出、接力 | emit / parallel / serial | 22.2s |
| 05 五种发法：抢答与洋葱 | bail / waterfall | 27.8s |
| 06 怎么选，只问两个问题 | 等不等、用不用返回值 | 20.7s |
| 07 一百条事件，五种分布 | 100 = 66/22/9/2/1，37 个监听者 | 24.6s |
| 08 bail 为什么只有一处 | webserver/authorize | 20.7s |
| 09 漏掉的那一次调用 | 忘 next = 静默否决 | 20.3s |
| 10 带走什么 | 三张地图 + 钩子 | 20.9s |

## 现场收据（都真跑过）

- 矩阵数格子：`demo/receipts-s2/E02-events/matrix-count.txt`
  —— 已声明 100 / emit 66 / waterfall 22 / parallel 9 / serial 2 / bail 1 / 会话事件 37 个监听者 / 未声明 11
- `waterfall-veto.txt`：调 next → 观察者 1 / 下游 1 / 内置 1，返回 `builtin-result`；
  **忘 next → 观察者 1 / 下游 0 / 内置 0，返回 `undefined`，无报错**
- 脚本：`projects/ep08-事件/probe/matrix-count.py`、`probe/waterfall-probe.ts`

## 校验

- `make verify` 全绿：G1–G11 + hyperframes check（63/63 对比度）
- 验收包：`projects/ep08-事件/renders/ep08-review/REVIEW.md`（65 张静帧 + 9 条切点 + 波形 + 字幕账）
- 字幕最密 5.9 音节/秒（线是 6）；必须复听 0 条
- 封面：`deepseek-whale-girl` 流水线，母题「事件与流」，seed 1159422963，1920×1080

## 发布物

- `publish/ep08/title.txt` · `tags.txt` · `desc.txt`
- `publish/ep08/cover.png` · `cover-base.jpg` · `cover-plan.json`
- `publish/ep08/result.json`（唯一权威）
- bvid `BV1mC1VzJEBt` · aid 117698075822966 · cid 44016469832
- 分区 科技/计算机技术（tid 231 · human_type2 1012）· 声明 含AI生成内容 · 标签 10 个

## 读法

15 句含拉丁词（emit / parallel / serial / bail / waterfall / next / import / agent），
`make listen` 逐句列出；多音字只有 4 处 `·` 提示（一句/认识），无必修项。

## 钩子

事件挂上了，插件挂错了会怎样？→ 生命周期（EP09）。
