#!/usr/bin/env python3
"""frames_stills.py — 每帧一张静帧，用来**看得见地**确认这一屏播什么。

为什么不用渲染：渲染要等配音、等时间轴、跑几分钟；而"这屏上的字对不对、位置对不对"
在静帧上就能判。`hyperframes snapshot` 只截图、不编码视频，七帧十几秒出齐。
排在配音之前，是因为内容错误在 HTML 之后才发现的代价，比在清单里发现高一个量级。

产物：
    renders/<ep>-stills/f01.png … f07.png        每帧一张（帧中后段，动画已铺完）
    renders/<ep>-stills/stills.json              帧 → 时间 → 文件，给验收包引用

抓取时刻取 `start + 0.6 × duration`：帧头上动画通常前 40% 就走完了，取后段能保证
这一帧该出现的东西都出现（包括逐句落点的最后一条）。开头 0.3s 的淡入会是一片黑。

用法：
    python3 ../../tools/frames_stills.py
    python3 ../../tools/frames_stills.py --dry-run      # 只打印要抓哪些时刻
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HF_CLI = Path.home() / ".agents/skills/hyperframes/scripts/plugin-cli.mjs"
ROOT = Path.cwd()

SCENE_RE = re.compile(
    r'class="scene"[^>]*data-composition-src="(?P<src>[^"]+)"'
    r'[^>]*data-start="(?P<start>[\d.]+)"[^>]*data-duration="(?P<dur>[\d.]+)"')
HEAD_RE = re.compile(r'<div class="scene"[^>]*>')
RATIO = 0.6
STILL_RE = re.compile(r"at-([\d.]+)s\.png$", re.I)


def infer_ep() -> str:
    m = re.match(r"^ep(\d+)", ROOT.name)
    if m:
        return f"ep{int(m.group(1)):02d}"
    nums: set[int] = set()
    for pat, base in (("renders/ep*-*.mp4", "renders"), ("publish/ep*", "publish")):
        for p in (ROOT / base).glob(pat.split("/", 1)[1]):
            n = re.match(r"^ep(\d+)", p.name)
            if n:
                nums.add(int(n.group(1)))
    return f"ep{max(nums):02d}" if nums else ""


def plan() -> list[dict]:
    index = ROOT / "index.html"
    if not index.is_file():
        raise SystemExit("✗ 当前目录没有 index.html（请在某一集的工程目录里运行）")
    html = index.read_text(encoding="utf-8")
    out = []
    for m in SCENE_RE.finditer(html):
        src = Path(m.group("src")).name
        num = re.search(r"frame-(\d+)\.html$", src)
        if not num:                      # captions 之类的组合不是画面帧
            continue
        start, dur = float(m.group("start")), float(m.group("dur"))
        out.append({"frame": int(num.group(1)) if num else len(out) + 1,
                    "start": start, "duration": dur,
                    "at": round(start + dur * RATIO, 2)})
    if not out:
        raise SystemExit("✗ index.html 里没有 data-composition-src 的 scene")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ep", default="", help="集号（默认从 renders/ 与 publish/ 推断）")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    ep = args.ep or infer_ep()
    if not ep:
        raise SystemExit("✗ 认不出集号：请用 --ep ep07 指定")
    out_dir = Path(args.out) if args.out else ROOT / "renders" / f"{ep}-stills"
    shots = plan()

    print(f"{ep} · {len(shots)} 帧")
    for s in shots:
        print(f"  F{s['frame']:<2} at {s['at']:>7.2f}s"
              f"（帧起 {s['start']:.2f} + {RATIO:g}×{s['duration']:.2f}）")
    if args.dry_run:
        print(f"（dry-run）将写 {out_dir}")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    times = ",".join(f"{s['at']:g}" for s in shots)
    cmd = ["node", str(HF_CLI), "snapshot", ".", "--at", times,
           "--no-end", "--output-dir", str(out_dir), "--json"]
    print(f"\n$ hyperframes snapshot --at {times}")
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=600)
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"✗ 快照失败：{e}")
        return 1
    blob = (p.stdout or "") + (p.stderr or "")
    if p.returncode != 0:
        print(blob[-2000:])
        print("✗ hyperframes snapshot 返回非零")
        return 1

    got = {}
    for f in sorted(out_dir.glob("*at-*s.png")):
        m = STILL_RE.search(f.name)
        if m:
            got[round(float(m.group(1)), 2)] = f

    rows, missing = [], []
    for s in shots:
        src = got.get(round(s["at"], 2))
        if src is None:                      # 时间对不上就取最近的一张
            near = min(got.items(), key=lambda kv: abs(kv[0] - s["at"])) if got else None
            src = near[1] if near and abs(near[0] - s["at"]) < 0.05 else None
        if src is None:
            missing.append(s["frame"])
            continue
        dst = out_dir / f"f{s['frame']:02d}.png"
        src.replace(dst)
        rows.append({"frame": s["frame"], "at": s["at"], "file": dst.name})

    (out_dir / "stills.json").write_text(
        json.dumps({"ep": ep, "ratio": RATIO, "shots": rows}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    print(f"✓ {len(rows)} 张静帧 → {out_dir}")
    if missing:
        print(f"⚠ 这些帧没抓到：{missing}")
        return 1
    print("看一眼这些图，再决定要不要配音：`open " + str(out_dir) + "`")
    return 0


if __name__ == "__main__":
    sys.exit(main())
