#!/bin/sh
# 取一份本机当前会话日志的快照，在同一份字节上跑三种读法。
# 快照是拷贝，跑完即删——仓库里只留计数，不留对话正文。
set -e
SRC="${1:-$HOME/.dsh/sessions/--Users-cyx-repo-yvideo--/session-0402beb8-3301-4b6f-9919-76309c8e9905/session.v4.jsonl.zstd}"
HERE=$(cd "$(dirname "$0")" && pwd)
TMP=$(mktemp /tmp/ep13-session-copy.XXXXXX)
trap 'rm -f "$TMP"' EXIT
cp "$SRC" "$TMP"
{
  echo "snapshot sha256 $(shasum -a 256 "$TMP" | cut -d' ' -f1)"
  echo "snapshot taken  $(date -Iseconds)"
  echo "source          $SRC"
  echo
  echo "== full =="
  node "$HERE/probe_log.mjs" "$TMP"
  echo
  echo "== cut 7 bytes =="
  node "$HERE/probe_log.mjs" "$TMP" --cut 7
  echo
  echo "== drop last frame =="
  node "$HERE/probe_log.mjs" "$TMP" --drop-last-frame
} | tee "$HERE/capture.txt"

{
  echo "本目录是一集的现场收据：只留结构与计数，不留对话正文。"
  echo
  echo "- capture.txt  同一份快照的三种读法（完整 / 砍 7 字节 / 丢最后一帧），由 capture.sh 生成"
  echo "- probe_log.mjs 读日志的探针：解 zstd 帧、逐行解析、只输出计数与头部"
  echo "- sources.txt  本集引用的每一行代码/文档，由 sources.sh 按行号从 DSH 仓库取"
  echo "- 快照是拷贝，跑完即删；原文件在 ~/.dsh/sessions/ 下，不复制进仓库"
  echo
  echo "screen 上不引用 capture.txt 里的帧数/行数：这一集正在被录，日志每说一句就长一行。"
} > "$HERE/README.md"
