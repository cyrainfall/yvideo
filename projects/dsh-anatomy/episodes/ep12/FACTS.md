# FACTS — ep12《执行世界》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-29 的工作区读取；复核命令一律在 DSH 仓库根执行。
本机收据在 `demo/receipts-s2/E06-sandbox/`，重跑命令见第六节。

## 一、沙箱是参数包装器，不是进程管理

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| `SandboxMode` 只有三值：`read-only` / `workspace-write` / `danger-full-access`；文档注释明说 `read-only` 只放行必需接收器（如 `/dev/null`），网络与进程可见性**不在这个词汇里** | `packages/sandbox/sandbox/src/index.ts:32-38` | `sed -n '32,38p' packages/sandbox/sandbox/src/index.ts` |
| `ConfinedSandboxMode` 是 `Exclude<SandboxMode, 'danger-full-access'>`——完全访问在**类型层**就不属于可包装的范围 | `packages/sandbox/sandbox/src/index.ts:40-41` | `sed -n '40,41p' packages/sandbox/sandbox/src/index.ts` |
| `SandboxPolicy` 每次调用携带，不固定在提供方：同一时刻两个消费方可用不同策略；被批准的重试是**新调用** | `packages/sandbox/sandbox/src/index.ts:78-89` | `sed -n '78,89p' packages/sandbox/sandbox/src/index.ts` |
| `ConfinedArgv` 四件事：包装后的 `argv`、`enforcement`、本后端 `denialSignatures`、`runnerFailureRules`；注释把拒绝方言点名为 bwrap 的 EROFS 文本、Landlock 的 EACCES、Seatbelt 的 EPERM | `packages/sandbox/sandbox/src/index.ts:107-133` | `sed -n '107,133p' packages/sandbox/sandbox/src/index.ts` |
| `SandboxProvider.confine(argv, policy, signal)` 的契约：**调用方 spawn 返回的 argv 代替自己的**；它不建进程 | `packages/sandbox/sandbox/src/index.ts:207-225` | `sed -n '207,225p' packages/sandbox/sandbox/src/index.ts` |
| 本地实现 `confine()` 只做三件事：规范化根、选后端、拼 runner argv；返回 `enforcement` / `denialSignatures` / `runnerFailureRules` | `packages/sandbox/sandbox-local/src/index.ts:343-364` | `sed -n '343,364p' packages/sandbox/sandbox-local/src/index.ts` |
| 平台链按平台选、再按探测仲裁：`darwin: ['seatbelt']`、`linux: ['bwrap','landlock']`、`win32: ['windows-acl']`；没有链的平台在 `confine()` 处以 `SANDBOX_UNAVAILABLE` fail closed | `packages/sandbox/sandbox-local/src/index.ts:178-186,546-549` | `sed -n '178,186p;546,549p' packages/sandbox/sandbox-local/src/index.ts` |
| Seatbelt 的只读 profile：`(deny file-write*)` + 唯一一条放行 `(literal "/dev/null")`；`workspace-write` 才追加工作区与额外根的 `subpath` | `packages/sandbox/sandbox-local/src/profiles.ts:53-60` | `sed -n '53,60p' packages/sandbox/sandbox-local/src/profiles.ts` |
| bwrap 的只读 profile 是 `--ro-bind / / --dev /dev --unshare-pid --proc /proc --die-with-parent`；`--unshare-pid` 是后端自己的做法，不是 `SandboxMode` 的承诺 | `packages/sandbox/sandbox-local/src/profiles.ts:16-23` | `sed -n '16,23p' packages/sandbox/sandbox-local/src/profiles.ts` |
| Landlock 只读：`readOnly: ['/']` + `readWrite: ['/dev/null']` | `packages/sandbox/sandbox-local/src/profiles.ts:30-37` | `sed -n '30,37p' packages/sandbox/sandbox-local/src/profiles.ts` |

## 二、消费方：完全访问不走这条路

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `SandboxBashExecutor.execute()` 在 `mode === 'danger-full-access'` 时直接 `super.execute(spec)`，只打上 `{ mode, denied: false }`——**不调 `confine()`** | `packages/shell/bash-sandbox/src/index.ts:92-96` | `sed -n '92,96p' packages/shell/bash-sandbox/src/index.ts` |
| 其余模式才 `confine(['bash','-c',command], policy)`，并把 `argv` 交给本地执行器 | `packages/shell/bash-sandbox/src/index.ts:99-104,187-189` | `sed -n '99,104p;187,189p' packages/shell/bash-sandbox/src/index.ts` |
| 前台结果：先判运行器失败，命中就抛 `SandboxUnavailableError`；否则报 `{ mode, denied, enforcement }` | `packages/shell/bash-sandbox/src/index.ts:115-124` | `sed -n '115,124p' packages/shell/bash-sandbox/src/index.ts` |
| 后台进程同样分开报：`runnerFailed` 与 `denied` 是两个字段，且 `denied` 在 `runnerFailed` 时不成立 | `packages/shell/bash-sandbox/src/index.ts:158-176` | `sed -n '158,176p' packages/shell/bash-sandbox/src/index.ts` |
| `ShellSandboxInfo` 是四个独立事实：`mode` / `denied` / 可选 `enforcement` / 可选 `runnerFailed`；注释明说"事实独立于退出状态" | `packages/shell/shell/src/types.ts:31-44` | `sed -n '31,44p' packages/shell/shell/src/types.ts` |

## 三、归因三步：顺序与证据

| 事实 | 出处 | 复核方式 |
|---|---|---|
| `classifyRunnerFailure()`：要求非零退出 → 过 `allowedExitCodes` 门控 → 按**整行精确**剥掉 `informationalLines` → 在余下行内不区分大小写匹配 `fatalSignatures` | `packages/sandbox/sandbox/src/diagnostics.ts:65-94` | `sed -n '65,94p' packages/sandbox/sandbox/src/diagnostics.ts` |
| `matchesSignature()`：非零退出 + stderr 命中签名才算；`exitCode === null`（信号终止）不算拒绝 | `packages/sandbox/sandbox/src/diagnostics.ts:96-107` | `sed -n '96,107p' packages/sandbox/sandbox/src/diagnostics.ts` |
| `isRunnerSpawnFailure()`：只认 `ENOENT` / `EACCES`，且 error.path 必须等于 argv[0]，并**独立排除**调用方 cwd 不可用的情况 | `packages/sandbox/sandbox/src/diagnostics.ts:33-62` | `sed -n '33,62p' packages/sandbox/sandbox/src/diagnostics.ts` |
| 消费方注释原文：`Runner failure outranks denial because the command did not run.` | `packages/shell/bash-sandbox/src/index.ts:118-119` | `sed -n '118,119p' packages/shell/bash-sandbox/src/index.ts` |
| Landlock 的运行器失败规则带 `allowedExitCodes: [125]`，并显式排除一行提示 `partial enforcement (older Landlock ABI)`——提示行不能被当成致命签名 | `packages/sandbox/sandbox-local/src/index.ts:251-260` | `sed -n '251,260p' packages/sandbox/sandbox-local/src/index.ts` |
| 三种后端的致命签名：bwrap `bwrap: `、Landlock `landlock-run: `（仅 125）、Seatbelt `sandbox-exec: `、Windows `windows-acl-run: `（仅 127） | `packages/sandbox/sandbox-local/src/index.ts:251-260` | 同上 |

## 四、拒绝方言与执行完整度

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 拒绝方言表：bwrap `read-only file system`、Landlock `permission denied`、Seatbelt `operation not permitted`、Windows ACL `access is denied` / `access to the path` / `permission denied` / `operation not permitted` | `packages/sandbox/sandbox-local/src/index.ts:220-236` | `sed -n '220,236p' packages/sandbox/sandbox-local/src/index.ts` |
| `ConfinedArgv.denialSignatures` 注释原文：消费方匹配的是**这个后端**的方言，而不是跨后端并集——"并集会声称某后端从没产生过的拒绝" | `packages/sandbox/sandbox/src/index.ts:117-125` | `sed -n '117,125p' packages/sandbox/sandbox/src/index.ts` |
| `SandboxEnforcement` 注释：`partial` 表示后端或旧内核 ABI 管不住承诺的每一项文件效果；要绝对边界的调用方不得把它当 `full` | `packages/sandbox/sandbox/src/index.ts:71-76` | `sed -n '71,76p' packages/sandbox/sandbox/src/index.ts` |
| 静态完整度表：bwrap / Landlock / Seatbelt 是 `full`，Windows ACL 是 `partial`；原因写明：NTFS 硬链接把一个文件对象别名到授权目录之外、读不受限、被别的 AppContainer ACL 过的树读不了 | `packages/sandbox/sandbox-local/src/index.ts:196-205` | `sed -n '196,205p' packages/sandbox/sandbox-local/src/index.ts` |

## 五、边界归谁：目录三层与 SSH

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 策略解析的唯一优先级：被批准的显式 mode > 会话最后一条 `sandbox/mode` 事件 > 部署默认 | `packages/sandbox/sandbox-policy/src/index.ts:198-225` | `sed -n '198,225p' packages/sandbox/sandbox-policy/src/index.ts` |
| 会话工作目录就是 `workspace-write` 的边界；Host 搬会话就搬边界；没有工作目录服务时退回会话头里的 cwd，再退回配置根 | `packages/sandbox/sandbox-policy/src/index.ts:230-245` | `sed -n '230,245p' packages/sandbox/sandbox-policy/src/index.ts` |
| `registerWritableRoot()` 返回 Cordis effect disposer；注释原文 "Grants are runtime-only and must be registered again after resume or fork"；Windows 上只有 Harness 文件工具遵守，进程权限不变 | `packages/sandbox/sandbox-policy/src/index.ts:240-269` | `sed -n '240,269p' packages/sandbox/sandbox-policy/src/index.ts` |
| 会话目录只有 Host 操作能改：`Only Host operations move it`；`set()` 的注释写明"模型给的路径会把写边界一起搬走" | `packages/session/working-directory/src/index.ts:84-86,188-204` | `sed -n '84,86p;188,204p' packages/session/working-directory/src/index.ts` |
| `sandbox/mode` 是 log-only 事件：一次切换就是一条事件，投影折叠；不进模型 transcript，重启后可重放 | `packages/sandbox/sandbox-policy/src/session-mode.ts:1-20,44-55` | `sed -n '1,20p;44,55p' packages/sandbox/sandbox-policy/src/session-mode.ts` |
| 基础 `FileSystem.processPathFromHostPath()` 返回 `undefined`（"这个执行世界读不了那个宿主文件"）；SSH 文件系统没有覆盖它 | `packages/fs/fs/src/index.ts:161-172`；`packages/ssh/fs-ssh/src/index.ts:16` | `sed -n '161,172p' packages/fs/fs/src/index.ts` |
| SSH 沙箱提供方把 `confine` 整个请求发给远端 helper，拿回远端后端算出的 argv / enforcement / 方言 / 失败规则；失败折成 `SANDBOX_UNAVAILABLE` | `packages/ssh/sandbox-ssh/src/index.ts:10-32` | `sed -n '10,32p' packages/ssh/sandbox-ssh/src/index.ts` |
| 断线不重放：协议注释 "the peer … rejects ambiguous operations on connection loss; it never replays requests"；取消也"never replays an ambiguous mutation" | `packages/ssh/ssh/src/protocol.ts:57`；`packages/ssh/ssh/src/index.ts:128` | `sed -n '57p' packages/ssh/ssh/src/protocol.ts` |
| 取消不回滚已完成的远端效果：`request()` 的 `signal` 注释写明 "does not undo completed remote effects"——所以断线后只能说"未确认"，不能说"没发生" | `packages/ssh/ssh/src/index.ts:127-135` | `sed -n '127,135p' packages/ssh/ssh/src/index.ts` |

## 六、现场演示收据（已录，可重跑）

| 收据 | 内容 | 重跑 |
|---|---|---|
| `demo/receipts-s2/E06-sandbox/seatbelt-deny.txt` | 本机 macOS 26.6.2 / Seatbelt。只读策略下：`rm -rf victim.txt` 被包成 `sandbox-exec -p '(version 1) (allow default) (deny file-write*) (allow file-write* (literal "/dev/null"))' -- bash -c …`，退出码 1，stderr `rm: …: Operation not permitted`，文件仍在；重定向写普通文件被拒；读成功；写 `/dev/null` 成功；同一条 `rm -rf` 在完全访问（不调 `confine`、直接 spawn）下退出码 0、文件被删；再用 DSH 自己的 `matchesSignature()` / `classifyRunnerFailure()` 判这份真实结果：`denied=true · runnerFailure=none`——是「跑过但被挡」，不是「没跑」 | `cd /Users/cyx/repo/deepseek-harness/packages/sandbox/sandbox-local && RECEIPT_DIR=/Users/cyx/repo/yvideo/projects/ep12-执行世界/demo/receipts-s2/E06-sandbox node --input-type=module < /Users/cyx/repo/yvideo/projects/ep12-执行世界/probe/sandbox_probe.mjs` |

收据的边界：走的是 `LocalSandboxProvider.confine()` + `spawnSync`，与 `dsh-bash-sandbox` 的
执行路径同构（同一次 `confine`、同一组事实），但没有经过完整的 tool 调用与审批链。
bwrap / Landlock / Windows ACL 三种方言没有本机实拍，只从源码引用。

## 七、与策划案 / 知识库的出入（改稿依据）

- 策划案写"沙箱是 argv 包装器，不建进程"，代码一致；但"不建进程"不等于"命令一定执行"——
  运行器可能根本没起来，这正是归因三步存在的理由，旁白把这一点讲成"没跑"和"被挡"两种命运。
- 策划案把 `danger-full-access` 说成"根本不进这套"；代码比这更强：它不在 `ConfinedSandboxMode`
  类型里（`sandbox/src/index.ts:41`），消费方是在**分支上**选另一条路，不是运行时把它塞给提供方。
- 策划案说"`enforcement: 'partial'` 是后端报告的事实"；核对后确认 Landlock 还会在每次受限运行
  的 stderr 上自报 `partial enforcement (older Landlock ABI)`（`sandbox-local/src/index.ts:255`），
  而且这行被显式列为提示行、不得当致命签名——"事实"与"故障"在这里被刻意分开。
- 策划案写"SSH 断线绝不重放可能已执行的操作"；代码注释在 `ssh/src/protocol.ts:57` 与
  `ssh/src/index.ts:128` 两处独立表述，属于协议级约束，不是某个工具自己的小心。
