#!/usr/bin/env python3
"""orchestration_census.py — 数一数这台机器上，编排五层到底留下了哪些日志事件。

判据只认磁盘：`~/.dsh/sessions/<workspace>/<session>/session.v*.jsonl.zstd`。
每条会话是 zstd 压缩的 JSONL，一行一个 session 事件；这里只数事件类型，
再抽一条 team/task 的**结构字段**（不打印任务正文），证明「快照 + revision」确实在日志里。

用法：
    python3 probe/orchestration_census.py                # 全机普查
    python3 probe/orchestration_census.py --sessions DIR # 只数某个目录
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import subprocess
import sys
from collections import Counter
from datetime import datetime

TYPES = [
    'subagent/descriptor',
    'subagent/catalog',
    'team/task',
    'team/mode',
    'plan/mode',
    'goal/change',
    'todo/write',
]
ACTIVATION = 'goal/activation-changed'


def decompress(path: str) -> str:
    out = subprocess.run(['zstd', '-dc', path], capture_output=True, text=True, check=False)
    if out.returncode != 0:
        raise RuntimeError(f'zstd failed on {path}: {out.stderr.strip()}')
    return out.stdout


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--sessions', default=os.path.expanduser('~/.dsh/sessions'))
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.sessions, '*', '*', 'session.v*.jsonl.zstd')))
    if not files:
        print(f'✗ 没有找到会话日志：{args.sessions}', file=sys.stderr)
        return 1

    counts = Counter()
    team_sample: dict | None = None
    goal_sample: dict | None = None
    sessions_with = {t: 0 for t in TYPES}
    scanned = 0
    failed = 0
    subagent_sessions = 0

    for path in files:
        try:
            text = decompress(path)
        except RuntimeError as exc:
            failed += 1
            print(f'  ! {exc}', file=sys.stderr)
            continue
        scanned += 1
        seen = set()
        first = True
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = event.get('type')
            if kind is None:
                continue
            if first:
                first = False
                if kind == 'session' and event.get('origin') == 'subagent':
                    subagent_sessions += 1
            counts[kind] += 1
            if kind in seen:
                continue
            seen.add(kind)
            if kind in sessions_with:
                sessions_with[kind] += 1
            if kind == 'team/task' and team_sample is None:
                task = (event.get('data') or {}).get('task') or {}
                team_sample = {
                    'type': kind,
                    'id': task.get('id'),
                    'revision': task.get('revision'),
                    'status': task.get('status'),
                    'blockedBy': task.get('blockedBy'),
                    'writeScopes': task.get('writeScopes'),
                }
            if kind == 'goal/change' and goal_sample is None:
                data = event.get('data') or {}
                goal = data.get('goal') or {}
                goal_sample = {
                    'type': kind,
                    'operation': data.get('operation'),
                    'phase': goal.get('phase'),
                    'revision': goal.get('revision'),
                    'roundsStarted': data.get('roundsStarted'),
                    'hasActivationField': 'activation' in json.dumps(data),
                }

    print('编排事件普查 · 本机会话日志')
    print(f'会话文件：{scanned} 份（解压失败 {failed} 份，其中子代理会话 {subagent_sessions} 份）')
    print(f'目录：{args.sessions}')
    print(f'时间：{datetime.now().astimezone().isoformat(timespec="seconds")}')
    print()
    print(f'{"事件":24} {"次数":>8} {"出现的会话数":>12}')
    for kind in TYPES:
        print(f'{kind:24} {counts.get(kind, 0):>8} {sessions_with.get(kind, 0):>12}')
    print()
    print(f'{ACTIVATION}：{counts.get(ACTIVATION, 0)} 次')
    print('  （不是 session 事件——它由 ctx.emit 发出，进程内实时推送，永不落盘）')
    print()
    if team_sample is not None:
        print('team/task 样本（只抽结构字段，不打印任务正文）：')
        print('  ' + json.dumps(team_sample, ensure_ascii=False, sort_keys=True))
    if goal_sample is not None:
        print('goal/change 样本：')
        print('  ' + json.dumps(goal_sample, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
