#!/usr/bin/env python3
"""cover_build.py — 从 `CONTENT.md` 的 `## 封面` 节渲染封面叠字层，并截成 PNG。

为什么封面要单独一个脚本：封面的字以前写在 `publish/cover-overlay.html` 里（手写），
而正片的内容在 `CONTENT.md`。两处各写各的，"封面说的和片子说的不是一回事"在结构上是允许的。
G12 已经能拦住了，但拦住之后还得有人把字抄一遍——那正是最容易抄错的一步。
所以版式里不再放文案，只放槽位：

    publish/cover-overlay.html     版式 + {{c-01}} … {{c-12}}     ← 设计资产，人改
    CONTENT.md `## 封面`           每块字与出处                      ← 内容，人确认
    renders/<ep>-cover.html        两者合成                          ← 本脚本生成
    renders/<ep>-cover.png         截图                              ← 本脚本生成（--png）

版式与清单对不上时脚本拒绝生成（缺槽/多槽），G12 也会红——两边都拦，是因为
"字没地方放"和"字没写进清单"是两种不同的错。

用法：
    python3 ../../tools/cover_build.py            # 生成叠字层
    python3 ../../tools/cover_build.py --png      # 顺便截图（1920×1080，无头 Chrome）
    python3 ../../tools/cover_build.py --check    # 生成物是否还描述当前清单
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import content_model as cm

CHROME = os.environ.get("CHROME") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SRC_RE = re.compile(r'src="([^"]+)"')
EM_RE = re.compile(r"\*([^*]+)\*")


def find_project() -> Path:
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / "CONTENT.md").is_file():
            return d
    raise SystemExit("✗ 当前目录及其上级都没有 CONTENT.md")


def render(text: str) -> str:
    """清单里的纯文本 → 上屏 HTML。`*强调*` 是唯一的标记。"""
    out = htmlmod.escape(text, quote=False)
    return EM_RE.sub(r"<em>\1</em>", out)


def absolutize(markup: str, base: Path) -> str:
    """生成物要落在 renders/，版式里的相对路径得先钉成绝对路径。"""
    def fix(m: re.Match) -> str:
        v = m.group(1)
        if re.match(r"^(?:[a-z]+:|/|data:)", v):
            return m.group(0)
        p = (base / v)
        return f'src="{p.resolve()}"' if p.exists() else m.group(0)
    return SRC_RE.sub(fix, markup)


def build(proj: Path, do_png: bool, dry: bool) -> int:
    doc = cm.read(proj / "CONTENT.md")
    fr = doc.frames.get(0)
    if fr is None:
        print("✗ CONTENT.md 里没有 `## 封面` 节")
        return 2
    layout = proj / cm.COVER_LAYOUT
    if not layout.is_file():
        print(f"✗ 找不到版式 {cm.COVER_LAYOUT}")
        return 2

    ep = cm.infer_ep(proj) or "ep"
    out_html = proj / "renders" / f"{ep}-cover.html"
    out_json = proj / "renders" / f"{ep}-cover.json"
    out_png = proj / "renders" / f"{ep}-cover.png"

    markup = layout.read_text(encoding="utf-8")
    slots = set(cm.PLACEHOLDER.findall(markup))
    ids = {r.id for r in fr.rows}
    missing_slot = sorted(ids - slots)
    orphan_slot = sorted(slots - ids)
    if missing_slot or orphan_slot:
        print("✗ 版式与清单对不上，拒绝生成：")
        for i in missing_slot:
            print(f"   清单有 {i}，版式里没有 {{{{ {i} }}}}")
        for s in orphan_slot:
            print(f"   版式有 {{{{ {s} }}}}，清单里没有这块字")
        return 1

    for row in fr.rows:
        markup = markup.replace("{{" + row.id + "}}", render(row.text))
    markup = absolutize(markup, layout.parent)

    left = cm.PLACEHOLDER.findall(markup)
    if left:
        print(f"✗ 还有没填的槽：{left}")
        return 1

    if dry:
        print(f"（dry-run）{ep} 封面 {len(fr.rows)} 块 → {out_html}")
        return 0

    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(markup, encoding="utf-8")
    out_json.write_text(json.dumps({
        "ep": ep,
        "sha256": cm.sha256(proj / "CONTENT.md"),
        "built_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "blocks": len(fr.rows),
        "layout": str(layout.relative_to(proj)),
        "html": out_html.name,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"✓ {out_html.relative_to(proj)}（{len(fr.rows)} 块字，版式 {layout.relative_to(proj)}）")

    if do_png:
        return shoot(out_html, out_png)
    return 0


# headless Chrome 的 --window-size 是"窗口"尺寸，视口比它少一条 UI 的高度（实测约 60px）。
# 直接按 1920×1080 截，画面底部会被裁掉一截——而且裁得很像"设计留白"，肉眼容易放过。
# 所以按 h+PAD 截，再从左上角裁回 h。PAD 只需大于那条差值，不是精确值。
PAD = 240


def shoot(page: Path, out: Path, w: int = 1920, h: int = 1080) -> int:
    if not Path(CHROME).exists():
        print(f"⚠ 没找到 Chrome（{CHROME}），跳过截图；用 CHROME=<路径> 指定")
        return 0
    raw = out.with_name(out.stem + "-raw.png")
    with tempfile.TemporaryDirectory(prefix="cover-chrome-") as profile:
        cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
               "--no-first-run", "--no-default-browser-check", "--mute-audio",
               "--allow-file-access-from-files", "--force-device-scale-factor=1",
               f"--user-data-dir={profile}", f"--window-size={w},{h + PAD}",
               "--virtual-time-budget=3000", f"--screenshot={raw}",
               f"file://{page.resolve()}"]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not raw.exists():
        print(f"✗ 截图失败：{(p.stderr or p.stdout)[-600:]}")
        return 1
    try:
        from PIL import Image
        im = Image.open(raw)
        im.crop((0, 0, w, h)).save(out)
        raw.unlink()
        size = f"{w}×{h}"
    except ImportError:
        raw.replace(out)
        size = f"（未裁切，PIL 不可用；窗口 {w}×{h + PAD}）"
    print(f"✓ {out.name}（{size}，{out.stat().st_size // 1024} KB）")
    return 0


def do_check(proj: Path) -> int:
    ep = cm.infer_ep(proj) or "ep"
    out_html = proj / "renders" / f"{ep}-cover.html"
    out_json = proj / "renders" / f"{ep}-cover.json"
    if not out_html.is_file() or not out_json.is_file():
        print(f"· {ep} 封面还没生成（make cover）")
        return 0
    want = json.loads(out_json.read_text(encoding="utf-8")).get("sha256")
    if want != cm.sha256(proj / "CONTENT.md"):
        print(f"✗ {ep} 封面是清单改之前生成的——重跑 make cover")
        return 1
    doc = cm.read(proj / "CONTENT.md")
    fr = doc.frames.get(0)
    got = set(cm.blocks_from_html(out_html))
    want_blocks = {r.key for r in fr.rows if r.key}
    if got != want_blocks:
        print(f"✗ {ep} 封面文字与清单不一致：多了 {sorted(got - want_blocks)[:3]}，"
              f"少了 {sorted(want_blocks - got)[:3]}")
        return 1
    print(f"✓ {ep} 封面与清单一致")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="")
    ap.add_argument("--png", action="store_true", help="顺便截图成 renders/<ep>-cover.png")
    ap.add_argument("--check", action="store_true", help="不生成，只判生成物是否过期")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    proj = Path(args.project).resolve() if args.project else find_project()
    if args.check:
        return do_check(proj)
    return build(proj, args.png, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
