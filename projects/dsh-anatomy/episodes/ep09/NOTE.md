# EP09 工作区归档 · 状态说明（2026-11-29 15:10 更新）

## 成片

- `projects/ep09-生命周期/renders/ep09.mp4`（系列副本 `renders/ep09-生命周期.mp4`）
- 1920×1080 · 30fps · H.264 + AAC 48k · **4:06.1**（246.075s）· 31.1 MB
- 渲染：2026-11-29 14:04，hyperframes 默认 5 workers，3m31.4s
- 10 帧 / 55 句 / 60 行字幕；时间轴 246.075s，成片实测偏差 +0.025s

## 这一集是什么

EP08 的收尾钩子是「事件挂上了，插件挂错了会怎样？」本集接住它：
**换一份插件，凭什么不漏。**

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 改一条，拆一遍 | 重挂载，拆不干净就多漏一份 | 18.6s |
| 02 领资源，签归还单 | 一切注册都是 effect，带 disposer；ctx.on 也是 | 24.5s |
| 03 正着建，倒着拆 | 逆序回卷；异步归还单并发，顺序依赖并进同一张单 | 19.4s |
| 04 等着，不是坏了 | inject 缺失静默停 PENDING；tools→systemPrompt 连锁 | 27.8s |
| 05 三轮对照 | 裸 timer 1→2→3 vs effect 1→1→1；PENDING 无报错 | 37.0s |
| 06 一份配置，两个身份 | interface + schema 双导出；普通对象校验形同虚设 | 22.5s |
| 07 三种读法 | rawConfig / effectiveConfig（判活看 state）/ resolveConfig | 24.1s |
| 08 换电池，不停机 | volatile 只换引用；读值只在本操作内有效 | 22.6s |
| 09 热替换没有魔法 | 删旧 → 等兑现 → 装新，失败回滚；HMR 自己 inject timer | 25.9s |
| 10 带走什么 | 判据「先问资源归谁管」+ 语法三集结业 | 23.7s |

## 现场收据（真跑过）

- `receipts-s2/E03-lifecycle/leak-probe.txt`：同一插件两种写法各重挂三轮——
  **裸 timer 采样 1 → 2 → 3**（旧实例全活着）；**effect 版 1 → 1 → 1**（每轮 restart 前 disposer 先兑现）；
  `inject` 缺提供方 → `fiber state: PENDING`，apply 从未运行，无任何报错
- 脚本：`probe/leak-probe.ts`（`npx tsx probe/leak-probe.ts` 可重跑）

## 校验

- `make verify` 全绿：G1–G8 + G10–G12 + hyperframes check（0 error / 0 warning）
- 验收包：`projects/ep09-生命周期/renders/ep09-review/REVIEW.md`（20 张帧图 + 9 条切点 + 波形 + 字幕账）
- 字幕最密 6.3 音节/秒 2 行（线是 6，人判可接受）；必须复听 0 条
- 封面：`deepseek-whale-girl` 流水线，母题「插件与装配」，seed 1059538201，1920×1080
- **本集新增闸门**：`make narrate` 前置 `script-gate`（§7.3 脚本定稿人签）——本集首发时因跳过人审产生，
  见 `doc/corrections.md` 2026-11-29 两条

## 发布物

- `publish/title.txt` · `tags.txt` · `desc.txt`
- `publish/cover.png` · `cover-base.jpg` · `cover-plan.json`
- `publish/result.json`（唯一权威）
- bvid `BV1xa1jzsEzk` · aid 117698444921634 · cid 44018634682
- 分区 科技/计算机技术（tid 231 · human_type2 1012）· 声明 含AI生成内容 · 标签 10 个
- 投稿后状态：审核中（B站处理需几分钟）

## 读法

12 句含拉丁词（effect / pending / volatile / apply / failed / agent），
`make listen` 逐句列出；多音字只有 5 处 `·` 提示（一句/重新/因为），无必修项。

## 钩子

语法三集讲完了。镜头转向干活的——一个 agent 怎么变成一队 agent？→ 编排栈（EP10）。
