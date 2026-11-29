#!/usr/bin/env python3
"""content_lock.py — 「这一版我确认过了」的唯一记录方式。

为什么需要它：清单如果只是"改了就算数"，那它和没有一样——任何人（包括 agent）
改一个字，页面上的内容就变了，而没有任何记录说明这版是谁认下的。确认不是为了
留个仪式，是为了让"改稿"这件事**自动作废上一版确认**，逼着人重新看一眼。

    make content-approve   打印这一次确认的是什么（帧数/字数/事实条目/未决提示），要你按 y
                           → 写 content-lock.json（入 git，可追溯到人和时间）
    make content-check     清单改过之后，G9 立刻红：确认已作废

它判不了的事：人是不是真的读了。工具能判的只有「确认的那一版 == 现在这一版」，
以及「没有确认过就不许往下走」。撒谎只能靠人——所以 lock 入 git，谁在什么时候
认下哪一版，是可查的。

用法：
    python3 tools/content_lock.py status
    python3 tools/content_lock.py approve [--by cyx] [--note "…"] [-y]
    python3 tools/content_lock.py reopen          # 撤销确认（要重走一遍）
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import content_model as cm


def git_head(proj: Path) -> str:
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=proj,
                             capture_output=True, text=True, timeout=10)
        return out.stdout.strip() or "?"
    except (OSError, subprocess.TimeoutExpired):
        return "?"


def find_project() -> Path:
    """从当前目录往上找 CONTENT.md——一集一工程，make 在工程目录里跑。"""
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / "CONTENT.md").is_file():
            return d
    raise SystemExit("✗ 当前目录及其上级都没有 CONTENT.md")


def do_status(proj: Path) -> int:
    md = proj / "CONTENT.md"
    doc = cm.read(md)
    state, lock = cm.lock_state(proj, md)
    if state == "ok":
        print(f"✓ 已确认：{lock.get('by')} · {lock.get('at')} · "
              f"{lock.get('frames')} 帧 {lock.get('blocks')} 块 · sha {cm.sha256(md)[:12]}")
    elif state == "stale":
        print(f"✗ 确认已作废：{lock.get('by')} 在 {lock.get('at')} 确认的那一版已被改动"
              f"（{len(doc.rows)} 块现在是新的）——改完重新 make content-approve")
        return 1
    else:
        print(f"· 未确认：{len(doc.rows)} 块屏上文字还没有人签字")
        return 0
    return 0


def do_approve(proj: Path, by: str, note: str, yes: bool) -> int:
    md = proj / "CONTENT.md"
    doc = cm.read(md)
    issues, _ = cm.report(doc, proj)
    # G9 是「确认已作废」——它正是 approve 要解决的那件事，不能反过来阻断重新确认。
    errs = [i for i in issues if i.level == "err" and not i.code.startswith("G9.")]
    if errs:
        print(f"✗ 有 {len(errs)} 条不一致，不能确认。先修：")
        for i in errs[:20]:
            print("   ", i)
        return 1

    facts = [r for r in doc.rows if r.src not in cm.SRC_PLAIN]
    warns = [i for i in issues if i.level == "warn"]

    print(f"\n本次确认：{proj.name}")
    print(f"  {len(doc.frames)} 帧 · {len(doc.rows)} 块屏上文字 · 其中带出处的事实 {len(facts)} 条")
    for n, fr in sorted(doc.frames.items()):
        print(f"    F{n} {fr.title}  {len(fr.rows)} 块")
    if warns:
        print(f"  ⚠ {len(warns)} 条提示（不阻断，但你应该知道）：")
        for i in warns[:10]:
            print("     ", i)
    print(f"\n确认之后，清单再改一个字，这一版确认即作废（G9 红）。")

    if not yes:
        try:
            ans = input("确定？[y/N] ").strip().lower()
        except EOFError:
            ans = ""
        if ans not in ("y", "yes"):
            print("已放弃，什么都没写。")
            return 1

    lock = {
        "ep": proj.name,
        "sha256": cm.sha256(md),
        "by": by,
        "at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "frames": len(doc.frames),
        "blocks": len(doc.rows),
        "facts": len(facts),
        "git_head": git_head(proj),
        "note": note,
    }
    (proj / cm.LOCK).write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n",
                                encoding="utf-8")
    print(f"✓ 已写 {cm.LOCK}（sha {lock['sha256'][:12]}）")
    return 0


def do_reopen(proj: Path) -> int:
    f = proj / cm.LOCK
    if not f.exists():
        print("· 本来就没有确认记录")
        return 0
    f.unlink()
    print(f"✓ 已撤销确认（删了 {cm.LOCK}）。改完再 make content-approve。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "approve", "reopen"])
    ap.add_argument("--project", default="")
    ap.add_argument("--by", default="cyx")
    ap.add_argument("--note", default="")
    ap.add_argument("-y", "--yes", action="store_true", help="不问，直接写（脚本用）")
    args = ap.parse_args()

    proj = Path(args.project).resolve() if args.project else find_project()
    if args.cmd == "status":
        return do_status(proj)
    if args.cmd == "approve":
        return do_approve(proj, args.by, args.note, args.yes)
    return do_reopen(proj)


if __name__ == "__main__":
    sys.exit(main())
