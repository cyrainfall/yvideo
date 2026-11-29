# CONTENT — ep13《不会撒谎的日志》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再动 HTML 版式。
> 反过来做（先写 HTML 再回头想内容）是这一集最贵的返工：改一句话要重排版式、重设锚点，
> 配完音还要重配、重算时间轴、重分字幕。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.13 · 第二季 | 固定 |
| c-03 | 要点 | LOG / 持久化 | 自有:封面英文母题与主题词拼合，正片不出现这两个词 |
| c-04 | 标题 | 不会撒谎的日志 | 文案 |
| c-05 | 副标 | 崩溃之后，*它还在* | 文案 |
| c-06 | 代码 | flush | 文件:packages/session/session-persistence/src/handle.ts:109 |
| c-07 | 代码 | turn/end | 采集:demo/receipts-s2/E07-log/capture.txt |
| c-08 | 代码 | session.v4.jsonl.zstd | 采集:demo/receipts-s2/E07-log/capture.txt |
| c-09 | 代码 | SESSION_FORMAT_VERSION = 4 | 采集:demo/receipts-s2/E07-log/sources.txt |
| c-10 | 代码 | unknown-state | 采集:demo/receipts-s2/E07-log/sources.txt |
| c-11 | 代码 | afterSeq: -1 | 采集:demo/receipts-s2/E07-log/sources.txt |
| c-12 | 标注 | S02E07 · 日志与持久化 | 自有:期号与主题词的拼合，无外部事实 |

## F1 一条日志

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 一条日志 | 文案 |
| f01-02 | 代码 | session.v4.jsonl.zstd | 采集:demo/receipts-s2/E07-log/capture.txt |
| f01-03 | 代码 | version: 4 | 采集:demo/receipts-s2/E07-log/capture.txt |
| f01-04 | 判据 | 只往后加 | 文件:packages/session/session-persistence/src/index.ts:143 |
| f01-05 | 判据 | 模型看见的，都已经记下了 | 文件:docs/subsystems/core.md:9 |
| f01-06 | 标注 | 现在 | 文案 |

## F2 两级承诺

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 两级承诺 | 文案 |
| f02-02 | 代码 | append | 文件:packages/session/session-persistence/src/handle.ts:97 |
| f02-03 | 数据 | 200 ms | 文件:packages/session/session-persistence-jsonl/src/storage.ts:37 |
| f02-04 | 要点 | 已接受 · 有序 · 本进程可见 | 文件:packages/session/session-persistence/src/handle.ts:89 |
| f02-05 | 代码 | flush | 文件:packages/session/session-persistence/src/handle.ts:109 |
| f02-06 | 标注 | 盘 | 文案 |
| f02-07 | 判据 | 只有刷盘承诺熬过崩溃 | 文件:packages/session/session-persistence/src/handle.ts:90 |
| f02-08 | 标注 | 请求模型前 | 文件:packages/session/session-checkpoint-policy/src/index.ts:58 |
| f02-09 | 标注 | 执行工具前 | 文件:packages/session/session-checkpoint-policy/src/index.ts:58 |
| f02-10 | 标注 | 下一步前 | 文件:packages/session/session-checkpoint-policy/src/index.ts:58 |

## F3 砍掉七个字节

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 砍掉七个字节 | 文案 |
| f03-02 | 数据 | 末尾 7 字节 | 采集:demo/receipts-s2/E07-log/capture.txt |
| f03-03 | 数据 | 1 | 固定 |
| f03-04 | 标注 | 段解不开 | 采集:demo/receipts-s2/E07-log/capture.txt |
| f03-05 | 判据 | 整段丢掉 | 文件:packages/session/session-persistence/src/index.ts:144 |
| f03-06 | 判据 | 前面的一条没少 | 采集:demo/receipts-s2/E07-log/capture.txt |
| f03-07 | 判据 | 能读到哪，算得出来 | 文件:packages/session/session-persistence/src/index.ts:143 |
| f03-08 | 标注 | 撕裂的尾巴不交出去 | 文件:packages/session/session-persistence/src/index.ts:144 |

## F4 有开始，没有结束

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 有开始，没有结束 | 文案 |
| f04-02 | 代码 | turn/start | 采集:demo/receipts-s2/E07-log/capture.txt |
| f04-03 | 标注 | 逻辑上没有收尾 | 文案 |
| f04-04 | 标注 | 补一条错误结果 | 文件:packages/core/session/src/repair.ts:99 |
| f04-05 | 标注 | step/end | 采集:demo/receipts-s2/E07-log/capture.txt |
| f04-06 | 标注 | turn/end | 采集:demo/receipts-s2/E07-log/capture.txt |
| f04-07 | 判据 | 追加，不是改写 | 文件:packages/core/agent-loop/src/index.ts:810 |
| f04-08 | 标注 | 原文未动 | 文案 |
| f04-09 | 代码 | interrupted | 文件:packages/core/session/src/types.ts:237 |
| f04-10 | 标注 | 刚才那个断口，是物理上断了 | 文案 |
| f04-11 | 标注 | 这个是逻辑上没有收尾 | 文案 |

## F5 文件不动

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 文件不动 | 文案 |
| f05-02 | 代码 | session.jsonl | 采集:demo/receipts-s2/E07-log/sources.txt |
| f05-03 | 代码 | session.v3.jsonl | 采集:demo/receipts-s2/E07-log/sources.txt |
| f05-04 | 代码 | session.v4.jsonl.zstd | 采集:demo/receipts-s2/E07-log/capture.txt |
| f05-05 | 标注 | 下一份 | 文案 |
| f05-06 | 判据 | 不改名 · 不替换 · 不删除 | 文件:.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:114 |
| f05-07 | 判据 | 已发布，永不回滚 | 文件:.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:106 |
| f05-08 | 判据 | 只新建，不覆盖 | 文件:packages/session/session-persistence-jsonl/src/generation.ts:833 |
| f05-09 | 判据 | 升级不是改旧文件，是长出一份新的 | 文案 |

## F6 一个真源

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 一个真源 | 文案 |
| f06-02 | 代码 | 4 | 固定 |
| f06-03 | 代码 | SESSION_FORMAT_VERSION = 4 | 采集:demo/receipts-s2/E07-log/sources.txt |
| f06-04 | 标注 | 0 | 固定 |
| f06-05 | 标注 | 1 | 固定 |
| f06-06 | 标注 | 2 | 固定 |
| f06-07 | 标注 | 3 | 固定 |
| f06-08 | 标注 | 4 | 固定 |
| f06-09 | 标注 | v0→1 | 固定 |
| f06-10 | 标注 | v1→2 | 固定 |
| f06-11 | 标注 | v2→3 | 固定 |
| f06-12 | 标注 | v3→4 | 固定 |
| f06-13 | 标注 | is missing | 文件:packages/session/session-format/src/chain.ts:68 |
| f06-14 | 标注 | 缺一段 | 文案 |
| f06-15 | 判据 | 少一段拒绝，多一段也拒绝 | 文件:packages/session/session-format/src/chain.ts:68 |
| f06-16 | 判据 | 宁可开不了，也不猜 | 文件:packages/session/session-format/src/chain.ts:74 |

## F7 迁移不是复制

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 迁移不是复制 | 文案 |
| f07-02 | 标注 | 解码 | 文案 |
| f07-03 | 标注 | 读物理行 | 文案 |
| f07-04 | 标注 | 转换 | 文案 |
| f07-05 | 标注 | 这一段自己的清单 | 文案 |
| f07-06 | 标注 | 目标 | 文案 |
| f07-07 | 标注 | 写出新一代 | 文案 |
| f07-08 | 要点 | 物理解码 可复用 | 文件:.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:70 |
| f07-09 | 要点 | 语义转换 不复用 | 文件:packages/session/session-format-v3-to-v4/README.md:185 |
| f07-10 | 标注 | 3→4：工具结果单独成事件 | 文件:packages/session/session-format-v3-to-v4/README.md:12 |
| f07-11 | 标注 | 3→4：消息来源改名 | 文件:packages/session/session-format-v3-to-v4/README.md:12 |
| f07-12 | 标注 | 3→4：补上缺的目录信息 | 文件:packages/session/session-format-v3-to-v4/README.md:12 |
| f07-13 | 判据 | 没读懂，就不能声称保住 | 文件:.agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md:76 |

## F8 不可逆的边界

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | 不可逆的边界 | 文案 |
| f08-02 | 标注 | 替换成功 | 文案 |
| f08-03 | 标注 | 替换失败 | 文案 |
| f08-04 | 标注 | 报错 | 文案 |
| f08-05 | 代码 | unknown-state | 采集:demo/receipts-s2/E07-log/sources.txt |
| f08-06 | 标注 | 状态未知 | 文案 |
| f08-07 | 判据 | 之后读写全部拒绝 | 文件:packages/storage/storage-domain/src/domain.ts:145 |
| f08-08 | 判据 | 停用 · 关闭 · 再打开 | 文件:docs/subsystems/storage.md:104 |
| f08-09 | 判据 | 改小版本号 ≠ 回滚 | 文件:docs/subsystems/storage.md:112 |
| f08-10 | 标注 | 逆转不了已经改过的数据 | 文件:docs/subsystems/storage.md:112 |
| f08-11 | 判据 | 写入失败 ≠ 没写 | 文件:docs/subsystems/storage.md:104 |

## F9 接着上次说

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 接着上次说 | 文案 |
| f09-02 | 标注 | 交出去的一段：连续 | 文件:packages/session/session-log-deepseek/src/types.ts:83 |
| f09-03 | 标注 | 水位 | 文案 |
| f09-04 | 代码 | afterSeq: -1 | 采集:demo/receipts-s2/E07-log/sources.txt |
| f09-05 | 要点 | 同会话 · 同格式版本 | 文件:packages/session/session-log-deepseek/src/index.ts:169 |
| f09-06 | 判据 | 允许再发，禁止缺口 | 文件:packages/session/session-log-deepseek/src/types.ts:83 |
| f09-07 | 标注 | fork 从零开始 | 文件:packages/session/session-log-deepseek/src/types.ts:97 |
| f09-08 | 标注 | 继承的确认，写的是父会话的编号 | 文件:packages/session/session-log-deepseek/src/types.ts:97 |
| f09-09 | 标注 | 下一集：两个程序的世界 | 固定 |
