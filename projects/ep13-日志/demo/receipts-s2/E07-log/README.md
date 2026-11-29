本目录是一集的现场收据：只留结构与计数，不留对话正文。

- capture.txt  同一份快照的三种读法（完整 / 砍 7 字节 / 丢最后一帧），由 capture.sh 生成
- probe_log.mjs 读日志的探针：解 zstd 帧、逐行解析、只输出计数与头部
- sources.txt  本集引用的每一行代码/文档，由 sources.sh 按行号从 DSH 仓库取
- 快照是拷贝，跑完即删；原文件在 ~/.dsh/sessions/ 下，不复制进仓库

screen 上不引用 capture.txt 里的帧数/行数：这一集正在被录，日志每说一句就长一行。
