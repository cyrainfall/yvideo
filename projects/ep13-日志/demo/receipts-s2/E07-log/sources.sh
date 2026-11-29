#!/bin/sh
# 本集屏幕上引用的每一行，都在 DSH 仓库里按行号取一次。重跑即重取。
# 用法：sh sources.sh /Users/cyx/repo/deepseek-harness
R="${1:-/Users/cyx/repo/deepseek-harness}"
cd "$R" || exit 1
echo "# sources — DSH $R @ $(git rev-parse --short=10 HEAD)"
echo "# captured $(date -Iseconds)"
echo
echo "## append / flush 两级承诺"
sed -n '86,112p' packages/session/session-persistence/src/handle.ts
echo
echo "## 写入窗口"
grep -n "LIVE_WRITE_BATCH_MAX_DELAY_MS = " packages/session/session-persistence-jsonl/src/storage.ts
echo
echo "## 格式版本唯一真源"
grep -n "SESSION_FORMAT_VERSION = 4" packages/core/session/src/types.ts
grep -n "satisfies typeof SESSION_FORMAT_VERSION" packages/session/session-persistence-sqlite/src/codec.ts
echo
echo "## interrupted 收尾"
grep -n "interrupted" packages/core/session/src/types.ts | sed -n '1,6p'
echo
echo "## 迁移链：相邻、缺一即拒"
grep -n "must declare adjacent\|is missing\|does not lead" packages/session/session-format/src/chain.ts
grep -n "currentVersion: 4" packages/session/session-format-catalog/src/generated.ts
echo
echo "## 迁移只写最终目标；已发布不回滚"
grep -n "never moves, replaces, or deletes\|never rolled back\|frozen V3 codec" .agents/notes/implemented/architecture/2026-08-31-released-session-format-migrations.md
echo
echo "## 3→4 不复用上一段的准入清单"
grep -n "does not run the complete released V3\|copy the V2→V3" packages/session/session-format-v3-to-v4/README.md
echo
echo "## 不可逆边界与改小版本戳"
grep -n "I/O failure after JSON replacement\|Lowering a saved stamp" docs/subsystems/storage.md
grep -n "unknown-state" packages/storage/storage/src/error.ts
echo
echo "## 水位：同会话、同代际、取最大"
grep -n "export function acceptedThrough\|acceptedFormatVersion !== session.header.version\|event.data.sessionId !== session.id\|if (acceptedSeq > throughSeq)\|readonly afterSeq\|inherited fork markers" packages/session/session-log-deepseek/src/index.ts packages/session/session-log-deepseek/src/types.ts
