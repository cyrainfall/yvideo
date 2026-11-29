# FACTS — ep08《事件》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`）。
本表行号按 2026-11-29 的工作区读取；所列文件当天均无未提交改动（`git status --short` 为空）。
复核命令一律在 DSH 仓库根执行。

## 一、事件与分发（Cordis 内核）

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| 分发模式类型只有五种：`emit` / `parallel` / `serial` / `bail` / `waterfall` | `vendor/cordis/src/events.ts:31` | `sed -n '31p' vendor/cordis/src/events.ts` |
| 提前终止值（bail value）判定：非 `null`、非 `false`、非 `undefined`；因此 `0` 与空串也会截断整条链 | `vendor/cordis/src/events.ts:12-13` | `sed -n '12,13p' vendor/cordis/src/events.ts` |
| `emit` 同步调用、不等待也不收集监听器返回值 | `vendor/cordis/src/events.ts:207-210` | `sed -n '207,210p' vendor/cordis/src/events.ts` |
| `serial` 依次 `await` 每个监听器，遇到第一个 bail value 就停 | `vendor/cordis/src/events.ts:218-224` | `sed -n '218,224p' vendor/cordis/src/events.ts` |
| `bail` 不 `await`，只看同步返回值，遇到第一个 bail value 就停 | `vendor/cordis/src/events.ts:232-238` | `sed -n '232,238p' vendor/cordis/src/events.ts` |
| `waterfall` 由监听器决定是否调 `next()`；不调即否决链的其余部分**与内置行为**，且不报错 | `vendor/cordis/src/events.ts:250-268` | `sed -n '250,268p' vendor/cordis/src/events.ts` |

## 二、事件矩阵（生成物，全库账本）

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 全库**已声明** harness 事件 **100 条**：`emit` 66 / `waterfall` 22 / `parallel` 9 / `serial` 2 / `bail` 1 | `docs/event-producer-consumer.zh.md:12-115`（`BEGIN GENERATED event-producer-consumer:events` 区间） | 数生成表（脚本见本节末） |
| **未声明**事件串另有 **11 条**（半正式契约，升级候选清单） | `docs/event-producer-consumer.zh.md:119-133`（`undeclared` 生成区间） | 同上脚本 |
| 矩阵由 TypeScript Program 生成，`BEGIN/END GENERATED` 区间不可手改 | `docs/event-producer-consumer.zh.md:1-2`、`:12` | `sed -n '1,12p' docs/event-producer-consumer.zh.md` |
| `session/event` 是 emit，监听者 **37 个**（全库最热的一条） | 声明 `packages/core/session/src/index.ts:85`；监听者数在同表 `session/event` 行的 Listeners 列 | 数同一行逗号分隔项 |
| `bail` 全库仅一行：`webserver/authorize`（`remote-connection` 与 `webserver` 派发，`connection` 监听） | 矩阵 `docs/event-producer-consumer.zh.md:98`；声明 `packages/host/webserver/src/index.ts:60`；派发 `:787` | `grep -c '| \`bail\` |' docs/event-producer-consumer.zh.md` → 1（仅该行模式列） |

数格子脚本（可重复）：

```bash
cd /Users/cyx/repo/deepseek-harness && python3 - <<'EOF'
import re
text = open('docs/event-producer-consumer.zh.md', encoding='utf-8').read()
for name, body in re.findall(r'<!-- BEGIN GENERATED (\S+) -->(.*?)<!-- END GENERATED', text, re.S):
    rows = [l for l in body.splitlines() if l.startswith('| `')]
    modes = {}
    for l in rows:
        cols = [c.strip() for c in l.strip('|').split('|')]
        modes[cols[1].strip('`')] = modes.get(cols[1].strip('`'), 0) + 1
        if cols[0].strip('`') == 'session/event':
            print('session/event listeners:', len([x for x in cols[4].split(',') if x.strip()]))
    print(name, len(rows), modes)
EOF
```

## 三、三域与各自的位置

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 会话事件 = 追加到日志并通过 `session/event` 广播的持久事实（重载后仍在） | `docs/architecture.zh.md:73` | `sed -n '73p' docs/architecture.zh.md` |
| Agent 事件（`agent/*`）= 携带活跃 Agent 的实时扩展点：inbox、步骤、状态、请求、验证、续跑 | `docs/architecture.zh.md:74`、`:112` | `sed -n '74p;112p' docs/architecture.zh.md` |
| 持久事件只有 `turn/*`、`step/*`、`system/message`、`user/message`、`assistant/message`、`assistant/attempt`、`tool/*`；其余是实时扩展点 | `docs/architecture.zh.md:112` | `sed -n '112p' docs/architecture.zh.md` |
| `agent/pre-step`、`agent/request`、`llm/stream` 与三个 `tools/*` 是 waterfall，监听器必须调 `next()`；`agent/turn-stopping` 是 serial，没有 `next()` | `docs/architecture.zh.md:112` | `sed -n '112p' docs/architecture.zh.md` |
| 扩展包依赖 dsh-agent 的**事件和服务**，不依赖 `agent-loop` 包 | `docs/capability-seams.zh.md:795` | `sed -n '795p' docs/capability-seams.zh.md` |
| `fs-observation-policy` 通过 `fs/*` 事件门禁贡献检查，不 import `tool-fs` | `docs/capability-seams.zh.md:811` | `sed -n '811p' docs/capability-seams.zh.md` |
| 观察型 waterfall 监听器必须调 `next()`，否则静默吞掉下游默认行为；这是本仓库常设规则 | `docs/cordis-tutorial/04-events.zh.md:138` | `sed -n '138p' docs/cordis-tutorial/04-events.zh.md` |

## 四、镜头要用的具体声明与派发点

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `session/event` 声明：`(this: Scoped<Session>, session, event): void` | `packages/core/session/src/index.ts:85` | `sed -n '85p' packages/core/session/src/index.ts` |
| `agent/created` 是 serial | `packages/core/agent/src/runtime-types.ts:291` | `sed -n '291p' packages/core/agent/src/runtime-types.ts` |
| `agent/pre-step` 声明为 waterfall（带 `next`） | `packages/core/agent/src/runtime-types.ts:351` | `sed -n '351p' packages/core/agent/src/runtime-types.ts` |
| `agent/pre-step` 的派发点在 agent loop | `packages/core/agent-loop/src/agent.ts:300` | `sed -n '300p' packages/core/agent-loop/src/agent.ts` |
| `agent/turn-stopping` 是 serial（返回值不是 `next`） | `packages/core/agent/src/runtime-types.ts:418` | `sed -n '418p' packages/core/agent/src/runtime-types.ts` |
| `tools/pre-execute` waterfall | `packages/core/tools/src/events.ts:18` | `sed -n '18p' packages/core/tools/src/events.ts` |
| `tools/execute` waterfall | `packages/core/tools/src/events.ts:29` | `sed -n '29p' packages/core/tools/src/events.ts` |
| `tools/post-execute` waterfall | `packages/core/tools/src/events.ts:41` | `sed -n '41p' packages/core/tools/src/events.ts` |
| `tools/result` 是 emit | `packages/core/tools/src/events.ts:49` | `sed -n '49p' packages/core/tools/src/events.ts` |
| `tools/pre-execute` / `tools/execute` / `tools/post-execute` 的派发点（pipeline） | `packages/core/tools/src/pipeline.ts:201`、`:311`、`:509` | `sed -n '201p;311p;509p' packages/core/tools/src/pipeline.ts` |
| `fs/write-intent` / `fs/edit-intent` / `fs/delete-intent` 均为 waterfall | `packages/fs/fs/src/index.ts:67`、`:75`、`:83` | `sed -n '67p;75p;83p' packages/fs/fs/src/index.ts` |
| `webserver/authorize` 声明（`@mode bail`） | `packages/host/webserver/src/index.ts:60` | `sed -n '52,60p' packages/host/webserver/src/index.ts` |
| `webserver/authorize` 派发用 `this.ctx.bail`，调用方自带默认：anonymous → allow，其余 deny 503 | `packages/host/webserver/src/index.ts:787-788` | `sed -n '785,789p' packages/host/webserver/src/index.ts` |

## 五、现场演示收据（已录，可重跑）

两份都是真跑出来的，脚本在 `probe/`，收据在 `demo/receipts-s2/E02-events/`：

| 收据 | 内容 | 重跑 |
|---|---|---|
| `demo/receipts-s2/E02-events/matrix-count.txt` | 已声明 100 / emit 66 / waterfall 22 / parallel 9 / serial 2 / bail 1 / 会话事件 37 个监听者 / 未声明 11 | `python3 probe/matrix-count.py` |
| `demo/receipts-s2/E02-events/waterfall-veto.txt` | 调 next：观察者 1 / 下游 1 / 内置 1，返回 `builtin-result`；忘 next：观察者 1 / 下游 0 / 内置 0，返回 `undefined`，无报错 | `npx tsx probe/waterfall-probe.ts` |

CONTENT.md 的出处写 `采集:demo/receipts-s2/E02-events/<文件>`，G11 才能回链。
