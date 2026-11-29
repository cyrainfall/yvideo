#!/usr/bin/env python3
"""EP08 收据脚本 —— 从生成的矩阵里数格子。

用法（仓库根或任意目录）：
    python3 probe/matrix-count.py
输出可供 CONTENT.md 用 `采集:demo/receipts-s2/E02-events/matrix-count.txt` 回链。
"""
import re
from pathlib import Path

DOC = Path('/Users/cyx/repo/deepseek-harness/docs/event-producer-consumer.zh.md')

text = DOC.read_text(encoding='utf-8')
blocks = re.findall(r'<!-- BEGIN GENERATED (\S+) -->(.*?)<!-- END GENERATED', text, re.S)
for name, body in blocks:
    rows = [l for l in body.splitlines() if l.startswith('| `')]
    if name.endswith(':events'):
        modes = {}
        for line in rows:
            cols = [c.strip() for c in line.strip('|').split('|')]
            modes[cols[1].strip('`')] = modes.get(cols[1].strip('`'), 0) + 1
            if cols[0].strip('`') == 'session/event':
                listeners = [x.strip() for x in cols[4].split(',') if x.strip()]
                print(f'session/event listeners: {len(listeners)}')
        print(f'declared events: {len(rows)}')
        for mode in ('emit', 'waterfall', 'parallel', 'serial', 'bail'):
            print(f'  {mode}: {modes.get(mode, 0)}')
    else:
        print(f'undeclared event strings: {len(rows)}')
