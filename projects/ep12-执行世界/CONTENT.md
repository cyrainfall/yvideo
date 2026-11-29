# CONTENT — ep12《执行世界》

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
| c-02 | 标注 | EP.12 · 第二季 | 固定 |
| c-03 | 要点 | SANDBOX / 执行世界 | 自有:封面英文母题；「执行世界」是本集标题词 |
| c-04 | 标题 | 执行世界 | 文案 |
| c-05 | 副标 | read-only 模式下的 rm -rf | 文案 |
| c-06 | 代码 | sandbox-exec | 文件:packages/sandbox/sandbox-local/src/index.ts |
| c-07 | 代码 | confine | 文件:packages/sandbox/sandbox/src/index.ts |
| c-08 | 代码 | denialSignatures | 文件:packages/sandbox/sandbox/src/index.ts |
| c-09 | 代码 | partial | 文件:packages/sandbox/sandbox/src/index.ts |
| c-10 | 代码 | Operation not permitted | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| c-11 | 代码 | rm -rf victim.txt | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| c-12 | 标注 | S02E06 · 沙箱与执行世界 | 自有:期号与主题词的拼合，无外部事实 |

## F1 一条删除命令

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 一条删除命令 | 文案 |
| f01-02 | 代码 | rm -rf victim.txt | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f01-03 | 数据 | exit 1 | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f01-04 | 判据 | 文件还在 | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f01-05 | 标注 | 写权限：未获得 | 文案 |

## F2 只换参数

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 只换参数 | 文案 |
| f02-02 | 代码 | bash -c 'rm -rf victim.txt' | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f02-03 | 代码 | sandbox-exec -p … -- bash -c … | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f02-04 | 标注 | confine() | 文件:packages/sandbox/sandbox/src/index.ts:225 |
| f02-05 | 要点 | argv · enforcement · denialSignatures · runnerFailureRules | 文件:packages/sandbox/sandbox/src/index.ts:112 |
| f02-06 | 判据 | 不建进程 | 文案 |

## F3 模式在词汇里

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 模式在词汇里 | 文案 |
| f03-02 | 要点 | read-only | 文件:packages/sandbox/sandbox/src/index.ts:38 |
| f03-03 | 要点 | workspace-write | 文件:packages/sandbox/sandbox/src/index.ts:38 |
| f03-04 | 要点 | danger-full-access | 文件:packages/sandbox/sandbox/src/index.ts:38 |
| f03-05 | 标注 | 前两种才进沙箱 | 文案 |
| f03-06 | 标注 | 不在词汇里 | 文案 |
| f03-07 | 代码 | export type ConfinedSandboxMode | 文件:packages/sandbox/sandbox/src/index.ts:41 |

## F4 只管文件

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 只管文件 | 文案 |
| f04-02 | 判据 | 文件效果 | 文案 |
| f04-03 | 标注 | 网络 · 进程可见性：不在词汇里 | 文件:packages/sandbox/sandbox/src/index.ts:35 |
| f04-04 | 要点 | workspaceRoot = 会话工作目录 | 文件:packages/sandbox/sandbox-policy/src/index.ts:230 |
| f04-05 | 标注 | resume / fork 后重新登记 | 文件:packages/sandbox/sandbox-policy/src/index.ts:245 |

## F5 真跑一次

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 真跑一次 | 文案 |
| f05-02 | 代码 | rm -rf victim.txt | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f05-03 | 代码 | Operation not permitted | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f05-04 | 数据 | exitCode: 1 | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f05-05 | 数据 | exitCode: 0 | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f05-06 | 判据 | victim 不在 | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |
| f05-07 | 判据 | 同一条命令，两个世界 | 文案 |
| f05-08 | 标注 | read-only → danger-full-access | 采集:demo/receipts-s2/E06-sandbox/seatbelt-deny.txt |

## F6 归因三步

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 归因三步 | 文案 |
| f06-02 | 要点 | 01 运行器没起来 → 从未运行 | 文件:packages/sandbox/sandbox/src/diagnostics.ts:65 |
| f06-03 | 要点 | 02 跑起来 → 被挡 | 文件:packages/sandbox/sandbox/src/diagnostics.ts:65 |
| f06-04 | 要点 | 03 都不是 → 命令自己失败 | 文件:packages/sandbox/sandbox/src/diagnostics.ts:65 |
| f06-05 | 判据 | 没跑 ≠ 被挡 | 文案 |

## F7 不是只看退出码

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 不是只看退出码 | 文案 |
| f07-02 | 代码 | classifyRunnerFailure | 文件:packages/sandbox/sandbox/src/diagnostics.ts |
| f07-03 | 标注 | informationalLines：整行剥掉 | 文件:packages/sandbox/sandbox/src/diagnostics.ts:86 |
| f07-04 | 标注 | fatalSignatures：只在剩余行里匹配 | 文件:packages/sandbox/sandbox/src/diagnostics.ts:90 |
| f07-05 | 判据 | exitCode 单独不够 | 文案 |

## F8 后端方言

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 后端方言 | 文案 |
| f08-02 | 代码 | DENIAL_SIGNATURES | 文件:packages/sandbox/sandbox-local/src/index.ts |
| f08-03 | 标注 | bwrap：read-only file system | 文件:packages/sandbox/sandbox-local/src/index.ts:226 |
| f08-04 | 标注 | Landlock：permission denied | 文件:packages/sandbox/sandbox-local/src/index.ts:227 |
| f08-05 | 标注 | Seatbelt：operation not permitted | 文件:packages/sandbox/sandbox-local/src/index.ts:228 |
| f08-06 | 判据 | 不能取并集 | 文案 |

## F9 完整与部分

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 完整与部分 | 文案 |
| f09-02 | 标注 | full / partial | 文件:packages/sandbox/sandbox/src/index.ts:76 |
| f09-03 | 标注 | 旧内核 · Windows ACL 缺口 | 文件:packages/sandbox/sandbox-local/src/index.ts:199 |
| f09-04 | 判据 | 要绝对边界，必须拒绝 partial | 文案 |

## F10 边界归谁

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f10-01 | 标题 | 边界归谁 | 文案 |
| f10-02 | 判据 | 写边界 = 工作目录 | 文件:packages/session/working-directory/src/index.ts:84 |
| f10-03 | 标注 | 模型：没有移动目录的工具 | 文件:packages/session/working-directory/src/index.ts:193 |
| f10-04 | 标注 | 只有 Host 操作能改 | 文件:packages/session/working-directory/src/index.ts:84 |

## F11 换一个世界

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f11-01 | 标题 | 换一个世界 | 文案 |
| f11-02 | 要点 | 文件系统 · 子进程 · 沙箱 | 文件:packages/ssh/sandbox-ssh/src/index.ts:9 |
| f11-03 | 标注 | 路径 · 可执行文件 · 工作目录 · 沙箱根 | 文件:packages/ssh/fs-ssh/src/index.ts:16 |
| f11-04 | 判据 | 断线不重放 | 文件:packages/ssh/ssh/src/protocol.ts:57 |
| f11-05 | 判据 | 未确认 ≠ 没发生 | 文件:packages/ssh/ssh/src/index.ts:132 |
| f11-06 | 标注 | Host | 文案 |
| f11-07 | 标注 | 远端 | 文案 |

## F12 收束

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f12-01 | 标题 | 收束 | 文案 |
| f12-02 | 要点 | 跑了 | 文案 |
| f12-03 | 要点 | 被挡 | 文案 |
| f12-04 | 要点 | 根本没跑 | 文案 |
| f12-05 | 要点 | 没能确认 | 文案 |
| f12-06 | 判据 | 执行世界的纪律：分开报 | 文案 |
| f12-07 | 标注 | 下一集：日志 | 固定 |
