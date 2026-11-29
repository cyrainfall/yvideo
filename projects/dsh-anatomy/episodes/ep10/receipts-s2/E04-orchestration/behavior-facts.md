# 子代理交付物：测试里被钉死的可观察行为

> 这是子代理 `behavior-facts` 的真实交付（2026-11-29，本机 DSH 会话内），
> 只读测试文件、没看实现。内容按原样保存，供 SCRIPT/FACTS 引用。

（原文见下）

## 重点六问

| 问题 | 结论 | 证据 |
|---|---|---|
| 团队过期 revision 被拒，错误码？ | 是，`TEAM_TASK_STALE_REVISION` | team.spec.ts:585；工具面文本 `stale team task`（tool-team.spec.ts:490） |
| blockedBy 成环被拒？ | 是，间接环与自环都是 `TEAM_TASK_DEPENDENCY_CYCLE` | team.spec.ts:646,652；日志层还单独抛 `dependency cycle`（projection-events.spec.ts:244） |
| 计划轮内只排队、pre-step 才提交？ | 是，`set()` 返回 `'queued'`，pre-step 才 fold | plan-mode.spec.ts:261,327；integration.spec.ts:215-216 |
| 目标 resume 在轮次预算耗尽时失败？ | 是，`GOAL_INVALID_TRANSITION`；加预算后可 resume | goal.spec.ts:428→429→432 |
| `goal/activation-changed` 进会话日志吗？ | 不落盘：测试监听 Cordis 事件，并断言 `disarm()` 后会话事件数不变 | goal.spec.ts:253,278；日志只折叠 `goal/change`（goal.spec.ts:143） |
| 待办整表替换，旧条目保留吗？ | 替换，不保留（last-write-wins） | tool-todo.spec.ts:104-117 |

## 其余可上屏的细节（节选）

- 委派：工具**立刻**返回，只给子代理名字（`{kind:'activation', name:'agent-1'}`），不给产出（tool-subagent.spec.ts:78,80）。
- 委派：深度用满时，往系统上下文塞一句「不要再委派，自己干」（depth-context.spec.ts:38-39）。
- 委派：有 `send_message` 且给了结构化输出时，父代理只收结果；否则收它的收尾原话（parent-result.spec.ts:37-39,70-71）。
- 团队：前置任务没完成不许认领（`TEAM_TASK_BLOCKED`）；完成后下游 `ready === true`（team.spec.ts:555-559,593）。
- 团队：任务日志必须从 revision 1 起连续，否则 `TEAM_STATE_CORRUPT`（projection-events.spec.ts:190,196,201）。
- 计划：落库位置被钉死为 `step/end < plan/mode < step/start`（integration.spec.ts:215-216）。
- 计划：pre-step 被拒时，排队中的切换保持排队，不丢也不提交（integration.spec.ts:249-253）。
- 目标：会话恢复 / fork 后轮次计数保留，但激活一律先放下（disarmed）（goal.spec.ts:207-221）。
- 待办：下一轮 `turn/start` 清空，`turn/end` 保留（projection.spec.ts:87,98）。
