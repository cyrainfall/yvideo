# FACTS — ep13《不会撒谎的日志》

核对基线：`/Users/cyx/repo/deepseek-harness`，HEAD `d98f5d6851`（DSH `0.2.3-alpha.1`，本季基线）。
本表行号按 2026-11-29 的工作区读取；复核命令一律在 DSH 仓库根执行。
本机收据在 `demo/receipts-s2/E07-log/`，重跑方式见该目录 `README.md` 与 `sources.sh`。

## 表 A · 两级承诺：append 与 flush

| 事实 | 出处（仓库路径:行号） | 复核方式 |
|---|---|---|
| `append` 的契约原文：解析时批次**已接受、有序、本后端实例可见**；持久化是 best-effort，后端可缓冲或批量物理写入；**只有解析的 `flush` 承诺熬过崩溃** | `packages/session/session-persistence/src/handle.ts:86-97` | `sed -n '86,97p' packages/session/session-persistence/src/handle.ts` |
| `flush` 是「唯一承诺存储的操作」：解析后每个已确认 append 都持久、会话对其他进程实体化；空的已创建会话在这里变得可列出 | `packages/session/session-persistence/src/handle.ts:99-109` | `sed -n '99,109p' packages/session/session-persistence/src/handle.ts` |
| 服务定义层同一句话：`append` 持久化 best-effort，`flush`（句柄级或服务级）是耐久屏障 | `packages/session/session-persistence/src/index.ts:141-156` | `sed -n '141,156p' packages/session/session-persistence/src/index.ts` |
| 从未实体化的会话，在崩溃前等于**从未存在**；`flush` 强制实体化 | `packages/session/session-persistence/src/index.ts:150-155` | `sed -n '150,155p' packages/session/session-persistence/src/index.ts` |
| 实时事件走**有界 write-behind 窗口**：`session/event` 进缓冲、按 `LIVE_WRITE_BATCH_MAX_DELAY_MS` 起定时器，到期后排空；`session/flush` 先 `drainLive()` 再 `flush()` | `packages/session/session-persistence-jsonl/src/storage.ts:37,273-285,562-572` | `sed -n '273,285p;563,572p' packages/session/session-persistence-jsonl/src/storage.ts` |
| 窗口上限 200 ms（常量 `LIVE_WRITE_BATCH_MAX_DELAY_MS = 200`） | `packages/session/session-persistence-jsonl/src/storage.ts:37` | `sed -n '37p' packages/session/session-persistence-jsonl/src/storage.ts` |
| 刷盘点即语义检查点：`llm/stream` 在适配器派发前 flush；`tools/execute` 在工具体前 flush；`agent/pre-step` 在下一步前 flush；检查点失败是 fail-closed（下游不被调用） | `packages/session/session-checkpoint-policy/src/index.ts:22-36,58-82` | `sed -n '22,36p;58,82p' packages/session/session-checkpoint-policy/src/index.ts` |

## 表 B · 崩溃留痕与恢复

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 收尾器扫描已持久日志：`turn/start` 打开轮次、`turn/end` 关闭；日志结束时仍有打开的轮次 → 需要收尾 | `packages/core/session/src/repair.ts:66-98` | `sed -n '66,98p' packages/core/session/src/repair.ts` |
| 收尾器产出顺序：先给未应答的工具调用补错误结果（`TOOL_OUTCOME_UNKNOWN` / `TOOL_NOT_STARTED`），再补 `step/end`，最后补 `turn/end { reason: { kind: 'interrupted' } }`；seq 接在最后一条真实事件之后，时间戳复用最后一条 | `packages/core/session/src/repair.ts:88-99,196-213` | `sed -n '100,120p;196,213p' packages/core/session/src/repair.ts` |
| 恢复路径原文：**先拿写所有权**（排除同一 id 的并发恢复），持久化只返回物理有效日志，语义修复是 agent 层的事；收尾事件**经同一个句柄、当一批普通事件追加** | `packages/core/agent-loop/src/index.ts:793-812` | `sed -n '793,812p' packages/core/agent-loop/src/index.ts` |
| `interrupted` 的契约：崩溃遗留的轮次在事后关闭时追加；冷读时由 session-query 合成；**循环从不在实时路径发它** | `packages/core/session/src/types.ts:228-237` | `sed -n '228,237p' packages/core/session/src/types.ts` |
| 撕裂的物理尾部**永不返回给读方**；写路径在第一次追加前截断它；撕裂帧里完整的事件会被恢复并在首次变更时重写 | `packages/session/session-persistence/src/index.ts:141-148`；`packages/session/session-persistence-jsonl/src/storage.ts:68-74,330-342` | `sed -n '330,342p' packages/session/session-persistence-jsonl/src/storage.ts` |
| 写锁不是日志记录：是写句柄整个生命周期持有的内核 `flock`（POSIX）或具名信号量（Windows），随句柄关闭或进程死亡释放；读方从不碰锁 | `packages/session/session-persistence-jsonl/src/lease.ts:1-22` | `sed -n '1,22p' packages/session/session-persistence-jsonl/src/lease.ts` |

## 表 C · 代际不可变

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 规范文件名编码格式代际：v0 是 `session.jsonl`，之后是 `session.vN.jsonl`；临时名、大写、前导零、`.v0`、带压缩后缀的名字都**不是**规范名 | `packages/session/session-format/src/filename.ts:5-32` | `sed -n '5,32p' packages/session/session-format/src/filename.ts` |
| 物理代际名在规范名后接压缩后缀：`.jsonl.zstd` / `.jsonl` | `packages/session/session-persistence-jsonl/src/format.ts:42-58` | `sed -n '42,58p' packages/session/session-persistence-jsonl/src/format.ts` |
| 迁移**从不移动、替换或删除**已提交的代际，只写最终当前目标；中间版本只存在于 stage 状态里 | `.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:114` | `sed -n '114p' .agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md` |
| 已发布的代际**永不回滚** | 同上 `:106` | `sed -n '106p' …released-session-format-migrations.md` |
| 发布原语：POSIX 用硬链接创建 + 目录 fsync；Windows 用不覆盖、write-through 的 `MoveFileExW`；目标已存在（EEXIST）时先比较已验证的迁移前缀，再决定接受 | 同上；`packages/session/session-persistence-jsonl/src/generation.ts:830-848` | `sed -n '830,848p' packages/session/session-persistence-jsonl/src/generation.ts` |
| 这个 seam 没有删除 API：日志一直积累在 `root` 下，直到外部清理 | `packages/session/session-persistence-jsonl/README.md:169` | `sed -n '169p' packages/session/session-persistence-jsonl/README.md` |

## 表 D · 一个真源，一条相邻链

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 格式版本是**单个手工真源**：`export const SESSION_FORMAT_VERSION = 4`；注释写明它单调、无主次版本号，且「同代际读方必须保留更早的表示」 | `packages/core/session/src/types.ts:63-90` | `sed -n '63,90p' packages/core/session/src/types.ts` |
| SQLite 后端用类型把常量绑在同一真源上：`SQLITE_SESSION_FORMAT_VERSION = 4 satisfies typeof SESSION_FORMAT_VERSION`——改一个不改编不过 | `packages/session/session-persistence-sqlite/src/codec.ts:10` | `sed -n '10p' packages/session/session-persistence-sqlite/src/codec.ts` |
| 每条迁移必须声明**相邻**一步：`to !== from + 1` 直接抛错 | `packages/session/session-format/src/chain.ts:24-33` | `sed -n '24,33p' packages/session/session-format/src/chain.ts` |
| 装配时从 v0 到当前版本逐段要；缺一段抛 `SessionFormatUnsupportedMigrationError` | `packages/session/session-format/src/chain.ts:60-70` | `sed -n '60,70p' packages/session/session-format/src/chain.ts` |
| 多出来、或不通向当前版本的边同样抛错 | `packages/session/session-format/src/chain.ts:71-75` | `sed -n '71,75p' packages/session/session-format/src/chain.ts` |
| 目录的当前代际是 4，四条边按 v0→1、1→2、2→3、3→4 装配 | `packages/session/session-format-catalog/src/generated.ts:17,26-30` | `sed -n '15,32p' packages/session/session-format-catalog/src/generated.ts` |

## 表 E · 迁移不是复制

| 事实 | 出处 | 复核方式 |
|---|---|---|
| V3→V4 **复用** V2→V3 的冻结 V3 codec（物理行解码）；每一段保留自己的源准入策略 | `.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:70` | `sed -n '70p' …released-session-format-migrations.md` |
| V3→V4 **不**运行完整的 V3 语义恢复器，也**不**复制 V2→V3 的事件/内容准入清单；物理解析、stage 转换、目标恢复是三件独立的事 | `packages/session/session-format-v3-to-v4/README.md:185` | `sed -n '185p' packages/session/session-format-v3-to-v4/README.md` |
| 3→4 这一步实际做的四件事：把工具结果抬成独立事件、改消息来源的名字、关闭有证据的中断轮次、补缺失的父级目录事实 | `packages/session/session-format-v3-to-v4/README.md:12` | `sed -n '12p' packages/session/session-format-v3-to-v4/README.md` |
| 核心判据原文：保留一个未知块而不理解它的字段，**不能**证明迁移保住了它的意思 | `.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:76`（历史内容准入段） | `grep -n "Preserving an unknown block" .agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md` |

## 表 F · 不可逆边界

| 事实 | 出处 | 复核方式 |
|---|---|---|
| JSON 替换**之后**发生的 I/O 失败，或 SQLite 回滚本身失败，会让保存结果**未知**——即使调用被拒绝；正确动作是停用并关闭后端与领域，重开之后再决定是否重试 | `docs/subsystems/storage.md:104`；`packages/storage/storage-json/README.md:60` | `sed -n '104p' docs/subsystems/storage.md` |
| `unknown-state` 是隔离态：该单元后续读、写、开都拒绝，`close` 仍可释放它 | `packages/storage/storage-domain/src/domain.ts:7,92,145,170`；`packages/storage/storage/src/error.ts:14` | `sed -n '7p;92p;145p;170p' packages/storage/storage-domain/src/domain.ts` |
| 「把版本号改小当作回滚」无效：手工改小保存的版本戳**不逆转已经发生的值转换**；要回退，只能用写新格式之前的备份 | `docs/subsystems/storage.md:112` | `sed -n '112p' docs/subsystems/storage.md` |
| 会话格式迁移与存储领域版本化各有 owner，互不迁移对方的物理布局与值 | `docs/subsystems/storage.md:112`（同段末句） | 同上 |

## 表 G · 跨请求续传（`dsh_session_log`）

| 事实 | 出处 | 复核方式 |
|---|---|---|
| 请求字段带 `afterSeq`（此前最高已确认位置，或 `-1`）与 `throughSeq`（本次带上限）；事件必须覆盖 `afterSeq + 1` 到 `throughSeq` 的**每一个**序列号 | `packages/session/session-log-deepseek/src/types.ts:74-84` | `sed -n '74,84p' packages/session/session-log-deepseek/src/types.ts` |
| `acceptedThrough()` 只折叠**同一会话 id** + **同一格式代际**的确认事件，取最大 `throughSeq`；其他一律跳过 | `packages/session/session-log-deepseek/src/index.ts:151-183` | `sed -n '151,183p' packages/session/session-log-deepseek/src/index.ts` |
| 首传 `afterSeq = -1`（折叠初值），随后按已确认水位继续；已被接受的前缀不会重发，除非确认本身没落盘 | `packages/session/session-log-deepseek/src/index.ts:151-158,206-218` | `sed -n '206,218p' packages/session/session-log-deepseek/src/index.ts` |
| 确认回调追加 `delivery-accepted` 事件；代码里明写「2xx 之后崩溃窗口内重复重放」是已知取舍（TODO 项） | `packages/session/session-log-deepseek/src/index.ts:249-262` | `sed -n '249,262p' packages/session/session-log-deepseek/src/index.ts` |
| 继承来的 fork 标记保留**父会话**的 id，所以在子会话里不计数——复制的分支从零开始 | `packages/session/session-log-deepseek/src/types.ts:97`；`index.ts:180` | `sed -n '97p' packages/session/session-log-deepseek/src/types.ts` |
| 一次请求带的是「能放进 `maxBytes` 的最长待传前缀」，默认 8 MiB；放不下就在同一位置等待，不跳事件 | `packages/session/session-log-deepseek/src/index.ts:50-58,220-245` | `sed -n '50,58p' packages/session/session-log-deepseek/src/index.ts` |

## 八、现场演示收据（已录，可重跑）

| 收据 | 内容 | 重跑 |
|---|---|---|
| `capture.txt` | 同一份快照的三种读法：完整 306 帧 / 662 行；砍 7 字节 → 1 帧校验失败、305 帧 660 行；丢掉最后一个完整帧 → 305 帧 660 行、0 失败。**两种砍法结果完全相同（660 行，前面一条不少）**——这是「能读到哪是算得出来的」那半句的证据。头部是 `version: 4`，`turn/start` 1 条、`turn/end` 0 条；66 条 `delivery-accepted`，最后 `throughSeq` 658 | `sh demo/receipts-s2/E07-log/capture.sh` |
| `sources.txt` | 本集引用的每一行代码/文档，按行号从仓库取一次（含 `SESSION_FORMAT_VERSION = 4`、`200`、相邻链报错句、`unknown-state`、水位三个条件） | `sh demo/receipts-s2/E07-log/sources.sh` |
| `README.md` | 快照 sha256 与来源路径；拷贝跑完即删，不留在仓库 | — |

## 九、与策划案 / 知识库的出入（改稿依据）

| 策划案 / 知识库的说法 | 代码/文档的事实 | 处理 |
|---|---|---|
| 「复用前一条边的 codec 就错（3→4 不可复用）」 | V3→V4 **复用** V2→V3 的冻结 V3 codec（物理解码），**不**复用 V2→V3 的事件/内容准入清单（语义转换） | 旁白与屏幕分开说：物理可以复用，语义不能 |
| 「锁最后释放」 | 锁不是日志记录，是写句柄生命周期持有的内核锁，关闭或进程死亡时释放；可检测的崩溃遗留是「有 start 没 end」 | 旁白只说「有开始、没结束」 |
| 「跨请求续传」 | 是 `dsh_session_log`：随模型请求发给服务端的日志后缀，不是浏览器增量 | F8 明说「跟着请求出去」，浏览器留给下一集 |
| 知识库 ch33 说 `interrupted` 是「唯一非循环发出」的 `TurnEndReason` | 代码里 `forked` 也「循环从不实时发」：`interrupted` 是崩溃恢复/冷读合成，`forked` 只出现在 fork 种子里 | 旁白改为「只在事后补记时出现」，不用「唯一」 |
| 知识库把会话持久化与 `ctx.storage` 领域版本化写在同一章 | 两条链 owner 不同、互不迁移（`docs/subsystems/storage.md:112` 末句） | 本集只讲会话日志；`ctx.storage` 的 downgrade 只借「改小版本戳不等于回滚」这一条 |
