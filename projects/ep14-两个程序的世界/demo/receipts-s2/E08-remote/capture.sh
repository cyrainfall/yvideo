#!/usr/bin/env bash
# 重跑本集的现场收据：对着正在运行的 DSH Host 发真 Remote 调用。
#
# 前置：
#   1. Host 在跑（本机 launchd，`bash ~/repo/deepseek-harness/scripts/restart-dsh-macos.sh --status`）
#   2. 从那条命令的输出里取 `token=` 后面的值
#
# 用法：
#   bash capture.sh                          # 自动从 --status 里抠 token
#   TOKEN=xxx bash capture.sh                # 手动给
#   BASE=http://127.0.0.1:3080 bash capture.sh
set -uo pipefail
cd "$(dirname "$0")"

DSH="${DSH:-$HOME/repo/deepseek-harness}"
BASE="${BASE:-http://100.64.0.2:3080}"

if [ -z "${TOKEN:-}" ]; then
  TOKEN="$(bash "$DSH/scripts/restart-dsh-macos.sh" --status 2>/dev/null \
    | grep '^token:' | sed 's/^token:[[:space:]]*//; s/^token=//')"
fi
if [ -z "${TOKEN:-}" ]; then
  echo "拿不到 token：Host 没在跑，或 --status 的输出格式变了。" >&2
  exit 1
fi

node probe_remote.mjs --base "$BASE" --token "$TOKEN"
