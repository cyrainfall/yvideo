# FACTS — ep10《五个刻度》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-29 的工作区读取；工作区虽有少量未提交改动，但**本表引用的所有文件均无改动**。
复核命令一律在 DSH 仓库根执行。

## 一、一条栈与同一形状

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 五层各是一个包：委派 `packages/subagent/subagent`、团队 `packages/team/agent-team`、计划 `packages/plan/plan-mode`、目标 `packages/goal/goal`、待办 `packages/todo/tool-todo` | 目录 | `ls packages/subagent/subagent packages/team/agent-team packages/plan/plan-mode packages/goal/goal packages/todo/tool-todo` |
| 六个事件都在 session 事件联合里：`goal/change`(:42)、`plan/mode`(:52)、`subagent/catalog`(:63)、`subagent/descriptor`(:64)、`team/task`(:71)、`todo/write`(:72) | `packages/core/session/src/known-event-types.ts:42,52,63-64,71-72` | `sed -n '40,73p' packages/core/session/src/known-event-types.ts` |
| 每层自注册投影（读模型）：计划 `:223`、目标 `:258`、团队 `:76`、待办 `:124`、子代理目录 `:218` | `packages/plan/plan-mode/src/index.ts:223`；`packages/goal/goal/src/index.ts:258`；`packages/team/agent-team/src/index.ts:76`；`packages/todo/tool-todo/src/index.ts:124`；`packages/subagent/subagent/src/index.ts:218` | `grep -n "sessionProjections.register" packages/{plan/plan-mode,goal/goal,team/agent-team,todo/tool-todo,subagent/subagent}/src/*.ts` |
| 团队工具**在步骤准备时**判定可用性（注释原文：Tools resolve availability at step preparation） | `packages/team/agent-team/src/index.ts:101-103`；消费方 `packages/team/tool-agent-team/src/index.ts:102-105` | `sed -n '100,104p' packages/team/agent-team/src/index.ts` |
| 计划的全部"强制"手段是提示词里的一段 `plan:policy`，不是权限 | `packages/plan/plan-mode/src/index.ts:196-210` | `sed -n '196,210p' packages/plan/plan-mode/src/index.ts` |

## 二、委派

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 唯一入口 `startActivation`；本地/外部两条路在**这一个函数里**分岔 | `packages/subagent/subagent/src/index.ts:274-299` | `sed -n '274,299p' packages/subagent/subagent/src/index.ts` |
| 路由开关是**方法在不在**：`provider.prepareContinuable` 存在 → 本地可继续；否则 → 只有 `start` 的外部一次性执行 | `packages/subagent/subagent/src/index.ts:286-299` | `sed -n '286,299p' packages/subagent/subagent/src/index.ts` |
| 预留 `childId`（可继续）必须配 `prepareContinuable`，否则 `UNSUPPORTED_CAPABILITY` | `packages/subagent/subagent/src/index.ts:276-278` | `sed -n '276,278p' packages/subagent/subagent/src/index.ts` |
| provider 契约：`start?` / `prepareContinuable?`，后者注释原文写「Method presence selects local activation execution」 | `packages/subagent/subagent/src/types.ts:330-372` | `sed -n '330,372p' packages/subagent/subagent/src/types.ts` |
| 停止原因是五种：`completed` / `aborted` / `error` / `max-tokens` / `refusal` | `packages/subagent/subagent/src/types.ts:250-264` | `sed -n '250,264p' packages/subagent/subagent/src/types.ts` |
| `result` **不因子级失败而 reject**：模型/传输失败以 `stopReason: 'error'` 结算；只有 seam 表达不了的基础设施故障才 reject | `packages/subagent/subagent/src/types.ts:308-312` | `sed -n '308,312p' packages/subagent/subagent/src/types.ts` |
| 容量只观测、不预留：`capacityOf` 返回占用与上限，源码注释 "without reserving capacity"（注释在 794） | `packages/subagent/subagent/src/manager.ts:791-801` | `sed -n '791,801p' packages/subagent/subagent/src/manager.ts` |
| `dispose()` 只释放这一次 activation（本体 `:748-750`）；`drainDescendants()` 才等整棵子树 | `packages/subagent/subagent/src/manager.ts:748-750,289-297` | `sed -n '748,750p;289,297p' packages/subagent/subagent/src/manager.ts` |
| 根名为 `lead`，子级名只在创建者名下唯一；成员全名是斜杠路径 | `packages/subagent/subagent/src/names.ts:1-13` | `sed -n '1,13p' packages/subagent/subagent/src/names.ts` |
| 目录记录写在**父**会话：`parent.append('subagent/catalog', …)` | `packages/subagent/subagent/src/catalog.ts:149-163` | `sed -n '149,163p' packages/subagent/subagent/src/catalog.ts` |
| 子会话自己写一条 `subagent/descriptor` | `packages/subagent/subagent/src/manager.ts:849` | `sed -n '849p' packages/subagent/subagent/src/manager.ts` |
| `list_agents` 的 `running` / `inactive` 只表示该子会话有没有活的 Agent（`sessions.get(...) === undefined ? 'inactive' : 'running'`）——**不是完成度** | `packages/subagent/subagent/src/list-children.ts:122` | `sed -n '122p' packages/subagent/subagent/src/list-children.ts` |

## 三、团队：比较并设置，不用锁

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 每条任务存**完整快照**：`id / revision / subject / description / status / ownerId? / ownerName? / blockedBy / writeScopes` | `packages/team/agent-team/src/types.ts:63-74` | `sed -n '63,74p' packages/team/agent-team/src/types.ts` |
| CAS：提交的 `expectedRevision` 不等于当前值 → `TEAM_TASK_STALE_REVISION` | `packages/team/agent-team/src/task-board.ts:129-134` | `sed -n '129,134p' packages/team/agent-team/src/task-board.ts` |
| 每次获准变更 `revision: current.revision + 1` | `packages/team/agent-team/src/task-board.ts:222-225` | `sed -n '222,225p' packages/team/agent-team/src/task-board.ts` |
| `blockedBy` 必须无环、不重复、指向未删除任务（三种违规：`missing` / `duplicate` / `cycle`） | `packages/team/agent-team/src/task-graph.ts:6,33-64` | `sed -n '33,64p' packages/team/agent-team/src/task-graph.ts` |
| `writeScopes` 是**提示**：重叠只产出 `writeScopeWarnings`，不回写快照、不拦操作 | `packages/team/agent-team/src/task-view.ts:36-57` | `sed -n '36,57p' packages/team/agent-team/src/task-view.ts` |
| 团队模式是根会话的单一开关，只有根能改；变更写一条 `team/mode` | `packages/team/agent-team/src/index.ts:112-118` | `sed -n '112,118p' packages/team/agent-team/src/index.ts` |
| 任务状态四态（枚举）：`pending` / `in_progress` / `completed` / `deleted`；各态语义见 ch29 参考表 | `packages/team/agent-team/src/types.ts:61` | `sed -n '61p' packages/team/agent-team/src/types.ts` |

## 四、计划：只有一行日志的最软一层

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `plan/mode` 载荷只有 `{ active }`；注释原文：**log-only, non-surface, whole-value replace** | `packages/plan/plan-mode/src/index.ts:49-56` | `sed -n '49,56p' packages/plan/plan-mode/src/index.ts` |
| `set()` 的全部结局就是四种：`committed` / `queued` / `cancelled` / `noop` | `packages/plan/plan-mode/src/index.ts:453-471` | `sed -n '453,471p' packages/plan/plan-mode/src/index.ts` |
| 轮次开着时只排队（`:458-460`）；**轮内 pre-step 是唯一追加点**，由 `agent/pre-step` 监听器提交 | `packages/plan/plan-mode/src/index.ts:458-460,227-247` | `sed -n '458,460p;227,247p' packages/plan/plan-mode/src/index.ts` |
| 提交时会 `session.append('plan/mode', …)`（`:468`）并注入一条用户通知（`:470`）——所以 transcript 里有那句通知，状态本身不进 transcript | `packages/plan/plan-mode/src/index.ts:467-470`；通知构造 `:491-500` | `sed -n '467,470p;491,500p' packages/plan/plan-mode/src/index.ts` |
| 策略段落 `plan:policy` 在计划模式激活（或排队中）时才渲染 | `packages/plan/plan-mode/src/index.ts:196-206` | `sed -n '196,206p' packages/plan/plan-mode/src/index.ts` |
| `exit_plan_mode` 在计划模式外调用 → `PLAN_NOT_ACTIVE`（`:324-325`）；批准 = 记录"静默待生效退出"（`:384-386`） | `packages/plan/plan-mode/src/index.ts:324-325,384-386` | `sed -n '324,325p;384,386p' packages/plan/plan-mode/src/index.ts` |

## 五、目标：两套状态叠一个修订号

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 四个持久阶段：`active` / `paused` / `blocked` / `complete` | `packages/goal/goal/src/types.ts:43-49` | `sed -n '43,49p' packages/goal/goal/src/types.ts` |
| `blockedReason`（`code` + `message`）**恰好只在 `blocked` 时存在** | `packages/goal/goal/src/types.ts:50-56,64-66` | `sed -n '50,56p;64,66p' packages/goal/goal/src/types.ts` |
| `activation` 是进程本地续跑资格，注释原文 **never persisted** | `packages/goal/goal/src/types.ts:97-98` | `sed -n '97,98p' packages/goal/goal/src/types.ts` |
| `goal/activation-changed` 是 **cordis `ctx.emit`**，不是 session 事件 → 不落盘 | `packages/goal/goal/src/types.ts:140-147`；发出点 `packages/goal/goal/src/index.ts:505` | `sed -n '140,147p' packages/goal/goal/src/types.ts` |
| CAS：每次变更必须 `next.revision === current.revision + 1`，否则拒绝 | `packages/goal/goal/src/fold.ts:194-198` | `sed -n '194,198p' packages/goal/goal/src/fold.ts` |
| `roundsStarted` 只由**获准的** `user/message` 推进：阶段必须 active、修订号当前、轮号恰好 +1、不超预算 | `packages/goal/goal/src/fold.ts:323-333` | `sed -n '323,333p' packages/goal/goal/src/fold.ts` |
| 轮次预算耗尽：先 `block(round-limit)`，不再续跑 | `packages/goal/goal-round-driver/src/index.ts:182-188` | `sed -n '182,188p' packages/goal/goal-round-driver/src/index.ts` |
| `resume` 只在预算仍有容量时成功 | `packages/goal/goal/src/index.ts:378-384` | `sed -n '378,384p' packages/goal/goal/src/index.ts` |
| 只有 `complete` 阶段的当前目标可被 `create` 直接替换，其他阶段须先 clear 或 resume | `packages/goal/goal/src/index.ts:300-313` | `sed -n '300,313p' packages/goal/goal/src/index.ts` |

## 六、待办：刻意最小的整表账本

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `TodoItem` 只有 `content` 与三态 `status`；**没有 id、优先级、activeForm**；每次写入整表替换（last-write-wins） | `packages/todo/tool-todo/src/types.ts:17-28` | `sed -n '17,28p' packages/todo/tool-todo/src/types.ts` |
| `todo/write` 载荷就是完整 `todos` 数组；投影直接取最新一份 | `packages/todo/tool-todo/src/types.ts:37-45`；`packages/todo/tool-todo/src/index.ts:119-130` | `sed -n '119,130p' packages/todo/tool-todo/src/index.ts` |

## 七、现场演示收据（已录，可重跑）

| 收据 | 内容 | 重跑 |
|---|---|---|
| `demo/receipts-s2/E04-orchestration/event-census.txt` | 本机 437 份会话日志（其中 264 份子代理会话）：`subagent/descriptor` 264、`subagent/catalog` 278、`team/task` 33（3 份会话）、`team/mode` 1、`goal/change` 30（13 份会话）、`todo/write` 99（26 份会话）、`plan/mode` **0**；`goal/activation-changed` **0**（不是 session 事件） | `python3 probe/orchestration_census.py` |
| `demo/receipts-s2/E04-orchestration/list-agents.txt` | 做这一集时现场开的子代理树两次快照：根 `lead`、子级 `fact-check` / `behavior-facts`；第二个交付完后由 `running` 变 `inactive` | 同一会话里再调一次 `list_agents` |
| `demo/receipts-s2/E04-orchestration/behavior-facts.md` | 子代理 `behavior-facts` 的真实交付：从测试文件提取的用户可见行为（错误码、日志顺序、激活不落盘） | 由子代理只读 `packages/*/tests/` 产出 |

## 与策划案 / 知识库的出入（改稿依据）

- **`plan/mode` 的措辞**：ch29 与策划案写「只进日志永不进 transcript」。核对后更精确：
  **状态**只进日志（`SessionEventMap` 里的 `plan/mode`，`:468` 的 append）；但**切换动作**会注入一条
  用户通知（`:470`、`:491-500`），那句通知在 transcript 里。旁白按精确版本写。
- **计划层没有现场**：本机 437 份会话里 `plan/mode` 为 0。不是拍不出，是这台机器从没进过计划模式；
  演示按"0 次 + 代码路径"讲，不补造事件。
- **团队事件有现场但不是本会话**：33 条 `team/task` 来自 3 份历史会话，收据只抽结构字段
  （`revision` / `status` / `blockedBy` / `writeScopes`），不打印任务正文。

## 八、测试里钉死的行为（旁白引用到的）

以下每条都能在测试里直接读到，复核命令给的是 `文件:行`：

| 声称的行为 | 出处 | 复核方式 |
|---|---|---|
| 委派工具**立刻**返回，只给名字不给产出（`{kind:'activation', name:'agent-1'}`） | `packages/subagent/tool-subagent/tests/tool-subagent.spec.ts:78-80` | `sed -n '74,82p' packages/subagent/tool-subagent/tests/tool-subagent.spec.ts` |
| 深度的系统提示：「不要再委派，自己干」 | `packages/subagent/tool-subagent/tests/depth-context.spec.ts:38-39` | `sed -n '36,41p' packages/subagent/tool-subagent/tests/depth-context.spec.ts` |
| 团队旧 revision → `TEAM_TASK_STALE_REVISION` | `packages/team/agent-team/tests/team.spec.ts:581-585` | `sed -n '579,587p' packages/team/agent-team/tests/team.spec.ts` |
| 依赖成环 / 自环 → `TEAM_TASK_DEPENDENCY_CYCLE` | `packages/team/agent-team/tests/team.spec.ts:646,652` | `sed -n '644,660p' packages/team/agent-team/tests/team.spec.ts` |
| 前置未完成 → `TEAM_TASK_BLOCKED`；完成后下游 `ready === true` | `packages/team/agent-team/tests/team.spec.ts:555-559,593` | `sed -n '553,595p' packages/team/agent-team/tests/team.spec.ts` |
| 计划轮内只排队：`set()` 返回 `'queued'`，`get()` 仍是 `{active:true,pending:false}` | `packages/plan/plan-mode/tests/plan-mode.spec.ts:261-273` | `sed -n '258,275p' packages/plan/plan-mode/tests/plan-mode.spec.ts` |
| 计划落库位置：`step/end < plan/mode < step/start` | `packages/plan/plan-mode/tests/integration.spec.ts:215-216` | `sed -n '213,218p' packages/plan/plan-mode/tests/integration.spec.ts` |
| 轮次预算耗尽 resume → `GOAL_INVALID_TRANSITION`；加预算后可 resume | `packages/goal/goal/tests/goal.spec.ts:428-432` | `sed -n '426,434p' packages/goal/goal/tests/goal.spec.ts` |
| `disarm()` 不追加会话事件（会话事件数不变）→ activation 不落盘 | `packages/goal/goal/tests/goal.spec.ts:278` | `sed -n '250,280p' packages/goal/goal/tests/goal.spec.ts` |
| 会话恢复 / fork 后轮次保留、activation 先放下 | `packages/goal/goal/tests/goal.spec.ts:207-221` | `sed -n '205,223p' packages/goal/goal/tests/goal.spec.ts` |
| 待办整表替换，旧条目不留 | `packages/todo/tool-todo/tests/tool-todo.spec.ts:104-117` | `sed -n '100,120p' packages/todo/tool-todo/tests/tool-todo.spec.ts` |
