# EP10 工作区归档 · 状态说明（2026-11-29 16:10 更新）

## 成片

- `projects/ep10-五个刻度/renders/ep10.mp4`（系列副本 `renders/ep10-五个刻度.mp4`）
- 1920×1080 · 30fps · H.264 + AAC 48k · **3:27.8**（207.800s）· 22.8 MB
- 渲染：2026-11-29 15:42，hyperframes 默认 5 workers，2m56.1s
- 10 帧 / 58 句 / 60 行字幕；时间轴 207.783s，成片实测偏差 +0.017s

## 这一集是什么

EP09 的收尾钩子是「语法讲完了，现在把镜头转向干活的」——本集接住它：
**五个名字（委派 / 团队 / 计划 / 目标 / 待办），是五个功能，还是一台机器？**

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 五个名字 | 按功能看像五个模块，按代码看是一台机器的五个刻度 | 12.1s |
| 02 一条栈 | 委派→团队→计划→目标；待办不占一层，是贯穿全栈的账本 | 15.6s |
| 03 同一个形状 | 日志事件（真相）→ 投影（读模型）→ 步骤边界（准入） | 16.9s |
| 04 先看日志 | 本机 437 份会话：278 / 99 / 33 / 30 / 0 条五类事件；计划 0 条 | 25.6s |
| 05 一个入口 | 只有 startActivation；prepareContinuable 在不在 = 路由开关 | 16.4s |
| 06 一棵树 | 根名 lead；派活只回名字；stop reason 五个值不是异常 | 24.6s |
| 07 不用锁 | 完整快照 + revision CAS + 无环依赖；writeScopes 只提示 | 19.4s |
| 08 最软的一层 | plan/mode 一行日志；四种结局；轮内 pre-step 唯一追加点 | 20.2s |
| 09 两套状态 | 持久阶段 + 进程本地 activation（永不落盘）+ revision | 26.0s |
| 10 五个刻度 | 待办整表覆盖；五档硬度收束；钩子 → 流式 | 30.9s |

## 现场收据（真跑过）

- `receipts-s2/E04-orchestration/event-census.txt`：全机 437 份会话日志（其中 264 份子代理会话）——
  `subagent/descriptor` 264、`subagent/catalog` 278、`todo/write` 99、`team/task` 33、
  `goal/change` 30、`plan/mode` **0**；`goal/activation-changed` 0 次（它是 `ctx.emit`，不落盘）
- `receipts-s2/E04-orchestration/list-agents.txt`：做这集时现场开的两个子代理，两次 `list_agents`
  快照——`behavior-facts` 交付完后从 `running` 变 `inactive`（running ≠ 完成度）
- `receipts-s2/E04-orchestration/behavior-facts.md`：子代理从测试文件里提取的可观察行为
  （错误码 `TEAM_TASK_STALE_REVISION` / `TEAM_TASK_DEPENDENCY_CYCLE`、日志顺序
  `step/end < plan/mode < step/start`、activation 不落盘）
- 脚本：`probe/orchestration_census.py`（`python3 probe/orchestration_census.py` 可重跑；
  数字会随新会话增长，收据是录那一刻的快照）

## 校验

- `make verify` 全绿：G1–G8 + G10–G12 + hyperframes check（0 error / 0 warning）
- 验收包：`projects/ep10-五个刻度/renders/ep10-review/REVIEW.md`（20 张帧图 + 9 条切点 + 波形 + 字幕账）
- 字幕最密 5.8 音节/秒 1 行；必须复听 0 条；ASR 仅 `lead` 一处疑似（英文 li:d 被中文模型写成「立的」，属预期）
- 封面：`deepseek-whale-girl` 流水线，母题「并发与调度」（conveyor），seed 104679099，
  底图水平镜像使角色靠右、左侧压暗放标题；围裙鲸鱼印花用 `stamp` 补
- 发布：`BV1cA1jzLEGi`（2026-11-29 16:07 投稿 · aid 117698696642908）· 分区 科技/计算机技术 ·
  声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`
