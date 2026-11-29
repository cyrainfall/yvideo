#!/usr/bin/env python3
"""stream_census.py — 把本机会话日志里真实发生过的模型流重新展开，数一遍。

判据只认磁盘：`~/.dsh/sessions/<workspace>/<session>/session.v*.jsonl.zstd`。
每条 assistant/message 或 assistant/attempt 事件带 `stream`，那是紧凑记录
（text-chunks / reasoning-chunks / tool-call-chunks / chunk），不是原始分片。
本脚本按 expandAssistantStream() 的规则把它展开回 StreamChunk 序列——这正是
「折叠必须可逆」的现场验证：展得开，才谈得上计费、追踪、重放。

用法：
    python3 probe/stream_census.py                 # 全机普查
    python3 probe/stream_census.py --sample N      # 另抽第 N 条回复的展开骨架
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

KINDS = [
    'block-start', 'text-delta', 'reasoning-delta', 'tool-call-delta',
    'block-end', 'usage', 'finish',
]
RECORD_KINDS = ['text-chunks', 'reasoning-chunks', 'tool-call-chunks', 'chunk']


def decompress(path: str) -> str:
    out = subprocess.run(['zstd', '-dc', path], capture_output=True, text=True, check=False)
    if out.returncode != 0:
        raise RuntimeError(f'zstd failed on {path}: {out.stderr.strip()}')
    return out.stdout


def expand(records: list) -> list:
    """Mirror expandAssistantStream(): restore every original delta boundary."""
    chunks = []
    for record in records:
        kind = record.get('type')
        if kind == 'chunk':
            chunks.append({'time': record['time'], 'chunk': record['chunk']})
            continue
        members = record['args'] if kind == 'tool-call-chunks' else record['texts']
        time = record['time0']
        for i, member in enumerate(members):
            if i > 0:
                time += record['dt'][i - 1]
            if kind == 'text-chunks':
                chunk = {'type': 'text-delta', 'index': record['index'], 'text': member}
            elif kind == 'reasoning-chunks':
                chunk = {'type': 'reasoning-delta', 'index': record['index'], 'text': member}
            else:
                chunk = {'type': 'tool-call-delta', 'index': record['index'], 'id': record['id'],
                         'argumentsDelta': member}
                if 'name' in record:
                    chunk['name'] = record['name']
            chunks.append({'time': time, 'chunk': chunk})
    return chunks


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--sessions', default=os.path.expanduser('~/.dsh/sessions'))
    ap.add_argument('--sample', type=int, default=-1, help='抽第 N 条（从 0 数）回复，打印展开骨架')
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.sessions, '*', '*', 'session.v*.jsonl.zstd')))
    if not files:
        print(f'✗ 没有找到会话日志：{args.sessions}', file=sys.stderr)
        return 1

    counts = Counter()
    record_counts = Counter()
    finishes = Counter()
    events_with_stream = 0
    sessions_with_stream = 0
    scanned = 0
    failed = 0
    samples = []
    sample_index = 0

    for path in files:
        try:
            text = decompress(path)
        except RuntimeError as exc:
            failed += 1
            print(f'  ! {exc}', file=sys.stderr)
            continue
        scanned += 1
        saw_stream = False
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get('type') not in ('assistant/message', 'assistant/attempt'):
                continue
            stream = (event.get('data') or {}).get('stream')
            if not isinstance(stream, list) or not stream:
                continue
            events_with_stream += 1
            saw_stream = True
            for record in stream:
                record_counts[record.get('type')] += 1
            expanded = expand(stream)
            for item in expanded:
                chunk = item['chunk']
                counts[chunk['type']] += 1
                if chunk['type'] == 'finish':
                    finishes[chunk['reason'].get('kind')] += 1
            if sample_index == args.sample or (args.sample < 0 and len(samples) < 3):
                samples.append((path, event, expanded))
            sample_index += 1
        if saw_stream:
            sessions_with_stream += 1

    total = sum(counts.values())
    print('模型流普查 · 本机会话日志（展开后）')
    print(f'会话文件：{scanned} 份（解压失败 {failed} 份），其中 {sessions_with_stream} 份有模型流')
    print(f'带流的消息/尝试事件：{events_with_stream} 条')
    print(f'展开出的原始分片：{total} 个')
    print(f'目录：{args.sessions}')
    print(f'时间：{datetime.now().astimezone().isoformat(timespec="seconds")}')
    print()
    print(f'{"分片类型":20} {"个数":>10} {"占比":>8}')
    for kind in KINDS:
        print(f'{kind:20} {counts.get(kind, 0):>10} {counts.get(kind, 0) / total * 100 if total else 0:>7.2f}%')
    print()
    print('紧凑记录（落盘形态）')
    for kind in RECORD_KINDS:
        print(f'{kind:20} {record_counts.get(kind, 0):>10}')
    print()
    print('结束原因')
    for kind, n in finishes.most_common():
        print(f'{kind:20} {n:>10}')

    if samples:
        print()
        print('展开骨架（抽一条真实回复）')
        for path, event, expanded in samples[:1]:
            print(f'  来源：{path}')
            print(f'  事件：{event.get("type")} seq={event.get("seq")} turn={(event.get("data") or {}).get("turn")} step={(event.get("data") or {}).get("step")}')
            print(f'  分片：{len(expanded)}')
            for i, item in enumerate(expanded[:12]):
                chunk = item['chunk']
                detail = chunk.get('text') or chunk.get('argumentsDelta') or chunk.get('blockType') or chunk.get('reason') or ''
                print(f'    {i:>3}  +{item["time"] - expanded[0]["time"]:>6}ms  {chunk["type"]:16} {str(detail)[:40]!r}')
            if len(expanded) > 12:
                print(f'    ... 其余 {len(expanded) - 12} 个')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
