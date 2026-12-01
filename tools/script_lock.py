#!/usr/bin/env python3
"""script_lock.py — 「这版旁白我读过」的唯一记录方式。

为什么需要它：SERIES-S2-PLAN §7.3 定的人工审校节点有两个——**脚本定稿**与**成片验收**。
后者有 make review 承接；前者此前只活在策划文档里，链路上没有任何东西拦
「SCRIPT.md 没人读过就开始配音」——EP09 因此被一路顺跑到成片（见 corrections.md 2026-11-29）。

现在它是链路上的硬闸：

    make script-approve   打印这一次确认的是什么（帧数/句数），要你按 y
                          → 写 script-lock.json（入 git，可追溯到人和时间）
    make narrate          前置 script-gate：无签或改过稿 → 拒绝合成，指名 make script-approve

它判不了的事：人是不是真的逐句读了。工具能判的只有「确认的那一版 == 现在这一版」，
以及「没确认就不许烧 GPU」。lock 入 git，谁在什么时候认下哪一版，是可查的。

用法：
    python3 tools/script_lock.py status
    python3 tools/script_lock.py approve [--by cyx] [--note "…"] [-y]
    python3 tools/script_lock.py reopen            # 撤销确认（要重走一遍）
    python3 tools/script_lock.py require            # 闸门用：无签/作废 → 退出 1
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from hashlib import sha256
from pathlib import Path

LOCK = "script-lock.json"
FRAME_RE = re.compile(r"^##\s*Frame\s+(\d+)", re.M)


def sha256_file(p: Path) -> str:
    return sha256(p.read_bytes()).hexdigest()


def find_script(project: str) -> Path:
    if project:
        md = Path(project).resolve() / "SCRIPT.md"
        if md.is_file():
            return md
        raise SystemExit(f"✗ {project} 里没有 SCRIPT.md")
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / "SCRIPT.md").is_file():
            return d / "SCRIPT.md"
    raise SystemExit("✗ 当前目录及其上级都没有 SCRIPT.md（在集工程目录里跑）")


def script_stats(md: Path) -> tuple[int, int]:
    """返回 (帧数, 旁白句数)。

    句数必须与 `gate_chain.script_frames()` 同口径：**一行一句**。
    曾经的 bug：`FRAME_RE.split` 把标题行 `— 两个尺寸` 留在内容块首行，
    于是每帧都多算一句（EP12 报 72 实际 57、EP13 报 75 实际 66、EP14 报 75 实际 67）。
    sha 判据不受影响，但签名时给人看的数字是错的——「你确认的是几帧几句」这句话本身不能撒谎。
    """
    text = md.read_text(encoding="utf-8")
    frames = 0
    sents = 0
    in_frame = False
    for line in text.splitlines():
        if FRAME_RE.match(line):
            frames += 1
            in_frame = True
            continue          # 标题行不是旁白
        if line.startswith("#"):
            in_frame = False  # 非 Frame 的标题结束当前帧
            continue
        t = line.strip()
        if in_frame and t and not t.startswith("|") and not t.startswith(">"):
            sents += 1
    return frames, sents


def lock_state(md: Path) -> tuple[str, dict]:
    f = md.parent / LOCK
    if not f.is_file():
        return "none", {}
    try:
        lock = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return "none", {}
    if lock.get("sha256") == sha256_file(md):
        return "ok", lock
    return "stale", lock


def git_head(md: Path) -> str:
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=md.parent,
                             capture_output=True, text=True, timeout=10)
        return out.stdout.strip() or "?"
    except (OSError, subprocess.TimeoutExpired):
        return "?"


def do_status(md: Path) -> int:
    state, lock = lock_state(md)
    if state == "ok":
        print(f"✓ 脚本已确认：{lock.get('by')} · {lock.get('at')} · "
              f"{lock.get('frames')} 帧 {lock.get('sents')} 句 · sha {lock['sha256'][:12]}")
    elif state == "stale":
        print(f"✗ 脚本确认已作废：{lock.get('by')} 在 {lock.get('at')} 确认的那一版已被改动"
              f"——改完重新 make script-approve")
        return 1
    else:
        print("· 脚本从未被人工确认过——配音前先 make script-approve（这就是 §7.3 的「脚本定稿」节点）")
    return 0


def do_approve(md: Path, by: str, note: str, yes: bool) -> int:
    state, old = lock_state(md)
    frames, sents = script_stats(md)

    if state == "stale":
        print(f"· 上一次确认（{old.get('by')} · {old.get('at')}）已被改动，本次将覆盖")
    print(f"\n本次确认：{md.parent.name}")
    print(f"  SCRIPT.md · {frames} 帧 · 约 {sents} 句旁白 · sha {sha256_file(md)[:12]}")
    print("  确认的含义：这版旁白你逐句读过，可以按它合成配音。")
    print("  确认之后，稿子再改一个字，这一版确认即作废（narrate 拒绝，需重新确认）。")

    if not yes:
        try:
            ans = input("确定？[y/N] ").strip().lower()
        except EOFError:
            ans = ""
        if ans not in ("y", "yes"):
            print("已放弃，什么都没写。")
            return 1

    lock = {
        "ep": md.parent.name,
        "sha256": sha256_file(md),
        "by": by,
        "at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "frames": frames,
        "sents": sents,
        "git_head": git_head(md),
        "note": note,
    }
    (md.parent / LOCK).write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n",
                                  encoding="utf-8")
    print(f"✓ 已写 {LOCK}（sha {lock['sha256'][:12]}）")
    return 0


def do_reopen(md: Path) -> int:
    f = md.parent / LOCK
    if not f.exists():
        print("· 本来就没有确认记录")
        return 0
    f.unlink()
    print(f"✓ 已撤销确认（删了 {LOCK}）。改完再 make script-approve。")
    return 0


def do_require(md: Path) -> int:
    state, lock = lock_state(md)
    if state == "ok":
        return 0
    if state == "stale":
        print(f"✗ 脚本在 {lock.get('by')} 确认之后被改过，确认已作废——重读一遍，"
              f"再 make script-approve（§7.3 脚本定稿节点）")
    else:
        print("✗ 这版旁白还没有人读过（script-lock 缺失）——先 make script-approve，"
              "人逐句过目之后才有资格烧 GPU 合成")
    return 1


def stats_selftest() -> int:
    """红绿回归：标题行不许被算成旁白句。

    这个 bug 从 EP12 起就在：每帧标题行 `— 两个尺寸` 被算成一句，8 帧多 8 句。
    sha 判据不受影响，但签名时给人看的那句「约 N 句旁白」是错的。
    """
    import tempfile

    md = """# SCRIPT — 自测

## 时长账

| 帧 | 标题 | 句数 |
|---|---|---|
| 1 | 甲 | 2 |

## Frame 1 — 甲标题

第一句。
第二句。

## Frame 2 — 乙标题

第三句。
"""
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "SCRIPT.md"
        p.write_text(md, encoding="utf-8")
        frames, sents = script_stats(p)
    bad = 0
    if frames != 2:
        print(f"✗ 帧数应为 2，实际 {frames}")
        bad += 1
    if sents != 3:
        print(f"✗ 句数应为 3（标题行不算），实际 {sents}")
        bad += 1
    print("✓ script_lock 句数口径自测通过" if not bad else f"✗ 自测失败 {bad} 条")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "approve", "reopen", "require", "stats-selftest"])
    ap.add_argument("--project", default="")
    ap.add_argument("--by", default="cyx")
    ap.add_argument("--note", default="")
    ap.add_argument("-y", "--yes", action="store_true", help="不问，直接写（脚本用）")
    args = ap.parse_args()

    # 自测不依赖工程目录，必须在 find_script 之前分发
    if args.cmd == "stats-selftest":
        return stats_selftest()
    md = find_script(args.project)
    if args.cmd == "status":
        return do_status(md)
    if args.cmd == "approve":
        return do_approve(md, args.by, args.note, args.yes)
    if args.cmd == "reopen":
        return do_reopen(md)
    return do_require(md)


if __name__ == "__main__":
    sys.exit(main())
