# CONTENT — ep10《五个刻度》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再动 HTML 版式。
> 反过来做（先写 HTML 再回头想内容）是这一集最贵的返工：改一句话要重排版式、重设锚点，
> 配完音还要重配、重算时间轴、重分字幕。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.10 · 第二季 | 固定 |
| c-03 | 要点 | ORCHESTRATION / 编排栈 | 自有:封面英文母题；「编排栈」正文 F2 有 |
| c-04 | 标题 | 五个刻度 | 固定 |
| c-05 | 副标 | 一条栈，五种硬度 | 文案 |
| c-06 | 代码 | startActivation | 文件:packages/subagent/subagent/src/index.ts |
| c-07 | 代码 | stop reason | 文件:packages/subagent/subagent/src/types.ts |
| c-08 | 代码 | revision | 文件:packages/team/agent-team/src/types.ts |
| c-09 | 代码 | pre-step | 文件:packages/plan/plan-mode/src/index.ts |
| c-10 | 代码 | plan/mode | 文件:packages/plan/plan-mode/src/index.ts |
| c-11 | 代码 | activation | 文件:packages/goal/goal/src/types.ts |
| c-12 | 标注 | S02E04 · 委派 / 团队 / 计划 / 目标 / 待办 | 自有:期号与五层名的拼合，无外部事实 |

## F1 五个名字
| f01-10 | 引用 | packages/core/session/src/known-event-types.ts:42-72 | 文件:packages/core/session/src/known-event-types.ts:42 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标注 | S02E04 · 编排 | 固定 |
| f01-02 | 标题 | 五个名字 | 文案 |
| f01-03 | 副标 | 把五个词摆回一台机器 | 文案 |
| f01-04 | 要点 | 委派 | 文件:packages/subagent/subagent |
| f01-05 | 要点 | 团队 | 文件:packages/team/agent-team |
| f01-06 | 要点 | 计划 | 文件:packages/plan/plan-mode |
| f01-07 | 要点 | 目标 | 文件:packages/goal/goal |
| f01-08 | 要点 | 待办 | 文件:packages/todo/tool-todo |
| f01-09 | 判据 | 一台机器 | 文案 |

## F2 一条栈
| f02-11 | 引用 | packages/core/session/src/known-event-types.ts:42-72 | 文件:packages/core/session/src/known-event-types.ts:42 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 一条栈 | 文案 |
| f02-02 | 要点 | 委派 | 固定 |
| f02-03 | 标注 | 谁执行 | 文案 |
| f02-04 | 要点 | 团队 | 固定 |
| f02-05 | 标注 | 怎么共享 | 文案 |
| f02-06 | 要点 | 计划 | 固定 |
| f02-07 | 标注 | 当前这一轮 | 文案 |
| f02-08 | 要点 | 目标 | 固定 |
| f02-09 | 标注 | 跨轮 | 文案 |
| f02-10 | 金句 | 待办：贯穿全栈的账本 | 文案 |

## F3 同一个形状
| f03-09 | 引用 | packages/team/agent-team/src/index.ts:101-103 | 文件:packages/team/agent-team/src/index.ts:101 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 同一个形状 | 文案 |
| f03-02 | 要点 | 日志事件 | 文件:packages/core/session/src/known-event-types.ts:42 |
| f03-03 | 标注 | 唯一真相 | 文案 |
| f03-04 | 要点 | 投影 | 文件:packages/todo/tool-todo/src/index.ts:124 |
| f03-05 | 标注 | 读模型 | 文案 |
| f03-06 | 要点 | 步骤边界 | 文件:packages/team/agent-team/src/index.ts:102 |
| f03-07 | 标注 | 准入 | 文案 |
| f03-08 | 判据 | 没生效，先问落在哪一格 | 文案 |

## F4 先看日志
| f04-09 | 引用 | demo/receipts-s2/E04-orchestration/event-census.txt | 文件:demo/receipts-s2/E04-orchestration/event-census.txt |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 先看日志 | 文案 |
| f04-02 | 标注 | 437 份会话 · 264 份子代理 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-03 | 数据 | 子代理目录 278 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-04 | 数据 | 待办写入 99 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-05 | 数据 | 团队任务 33 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-06 | 数据 | 目标变更 30 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-07 | 数据 | 计划模式 0 | 采集:demo/receipts-s2/E04-orchestration/event-census.txt |
| f04-08 | 判据 | 最软的一层，不用也不影响什么 | 文案 |

## F5 一个入口
| f05-07 | 引用 | packages/subagent/subagent/src/index.ts:274-299 | 文件:packages/subagent/subagent/src/index.ts:274 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 一个入口 | 文案 |
| f05-02 | 代码 | startActivation | 文件:packages/subagent/subagent/src/index.ts |
| f05-03 | 判据 | 方法在不在 | 文件:packages/subagent/subagent/src/index.ts:286 |
| f05-04 | 要点 | 本地可继续 | 文件:packages/subagent/subagent/src/index.ts:287 |
| f05-05 | 要点 | 外部一次 | 文件:packages/subagent/subagent/src/index.ts:298 |
| f05-06 | 金句 | 方法存在，就是路由开关 | 文案 |

## F6 一棵树
| f06-08 | 引用 | packages/subagent/subagent/src/types.ts:250-264 | 文件:packages/subagent/subagent/src/types.ts:250 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 一棵树 | 文案 |
| f06-02 | 代码 | lead | 文件:packages/subagent/subagent/src/names.ts |
| f06-03 | 代码 | fact-check | 采集:demo/receipts-s2/E04-orchestration/list-agents.txt |
| f06-04 | 代码 | behavior-facts | 采集:demo/receipts-s2/E04-orchestration/list-agents.txt |
| f06-05 | 标注 | running 只表示还活着 | 文案 |
| f06-06 | 要点 | completed · aborted · error · max-tokens · refusal | 文件:packages/subagent/subagent/src/types.ts:250 |
| f06-07 | 判据 | 结局是 stop reason，不是异常 | 文案 |

## F7 不用锁
| f07-09 | 引用 | packages/team/agent-team/src/task-board.ts:129-134 | 文件:packages/team/agent-team/src/task-board.ts:129 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 不用锁 | 文案 |
| f07-02 | 代码 | revision 1 | 文件:packages/team/agent-team/src/task-board.ts |
| f07-03 | 代码 | revision 2 | 文件:packages/team/agent-team/src/task-board.ts |
| f07-04 | 代码 | revision 3 | 文件:packages/team/agent-team/src/task-board.ts |
| f07-05 | 判据 | stale 就拒绝 | 文件:packages/team/agent-team/src/task-board.ts:129 |
| f07-06 | 标注 | 依赖无环 | 文件:packages/team/agent-team/src/task-graph.ts:58 |
| f07-07 | 标注 | writeScopes · 仅提示 | 文件:packages/team/agent-team/src/task-view.ts:41 |
| f07-08 | 金句 | 锁防同时写，修订号防写错版本 | 文案 |

## F8 最软的一层
| f08-09 | 引用 | packages/plan/plan-mode/src/index.ts:49-56 | 文件:packages/plan/plan-mode/src/index.ts:49 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 最软的一层 | 文案 |
| f08-02 | 代码 | 'plan/mode': { active: boolean } | 文件:packages/plan/plan-mode/src/index.ts:55 |
| f08-03 | 要点 | committed | 文件:packages/plan/plan-mode/src/index.ts:453 |
| f08-04 | 要点 | queued | 文件:packages/plan/plan-mode/src/index.ts:453 |
| f08-05 | 要点 | cancelled | 文件:packages/plan/plan-mode/src/index.ts:453 |
| f08-06 | 要点 | noop | 文件:packages/plan/plan-mode/src/index.ts:453 |
| f08-07 | 标注 | pre-step · 轮内唯一追加点 | 文件:packages/plan/plan-mode/src/index.ts:229 |
| f08-08 | 判据 | 只改提示词，不改权限 | 文案 |

## F9 两套状态
| f09-10 | 引用 | packages/goal/goal/src/types.ts:97-98 | 文件:packages/goal/goal/src/types.ts:97 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 两套状态 | 文案 |
| f09-02 | 要点 | 持久阶段 | 文件:packages/goal/goal/src/types.ts:44 |
| f09-03 | 代码 | active / paused / blocked / complete | 文件:packages/goal/goal/src/types.ts |
| f09-04 | 标注 | blocked 带 code 与 message | 文件:packages/goal/goal/src/types.ts:64 |
| f09-05 | 要点 | 进程本地 | 文件:packages/goal/goal/src/types.ts:97 |
| f09-06 | 代码 | activation | 文件:packages/goal/goal/src/types.ts |
| f09-07 | 标注 | 永不落盘 | 文件:packages/goal/goal/src/types.ts:97 |
| f09-08 | 数据 | revision +1 | 文件:packages/goal/goal/src/fold.ts:196 |
| f09-09 | 判据 | 预算耗尽，先记受阻 | 文件:packages/goal/goal-round-driver/src/index.ts:182 |

## F10 五个刻度
| f10-09 | 引用 | packages/subagent/subagent/src/manager.ts:791-801 | 文件:packages/subagent/subagent/src/manager.ts:791 |

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f10-01 | 标题 | 五个刻度 | 文案 |
| f10-02 | 要点 | 委派 · 硬 | 文件:packages/subagent/subagent/src/manager.ts:719 |
| f10-03 | 要点 | 团队 · 硬 | 文件:packages/team/agent-team/src/task-board.ts:129 |
| f10-04 | 要点 | 计划 · 软 | 文件:packages/plan/plan-mode/src/index.ts:52 |
| f10-05 | 要点 | 目标 · 硬 | 文件:packages/goal/goal/src/index.ts:378 |
| f10-06 | 要点 | 待办 · 覆盖 | 文件:packages/todo/tool-todo/src/types.ts:29 |
| f10-07 | 判据 | 不是五个功能，是一台机器 | 文案 |
| f10-08 | 标注 | 下一集：token 的河道 | 文案 |
