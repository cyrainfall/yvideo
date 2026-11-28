#!/usr/bin/env python3
"""content_bootstrap.py — 从现有 frame HTML 反向抽出 CONTENT.md 草稿。

**只在老集上有用。** 新集的正确顺序是：先写 CONTENT.md，再由清单生成骨架——
那才是"先确认内容再动手"的意思。老集（EP01–EP07）HTML 已经写完，字已经压在版式里，
所以只能反过来：把屏上文字从 HTML 里搬进清单，人补上出处，从此以清单为准。

凡是"看起来是事实"的块（数字、代码行、文件路径），出处一律留 `?待填`，
让 G11 红给你看——不猜。猜出来的出处比没有出处更危险：它看起来像核过了。

用法：
    python3 ../../tools/content_bootstrap.py                       # 输出到 ./CONTENT.md 草稿
    python3 ../../tools/content_bootstrap.py --root /path/to/repo   # 写核核对根
    python3 ../../tools/content_bootstrap.py --dry-run              # 只看会写什么
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import content_model as cm

CJK = re.compile(r"[\u4e00-\u9fff]")
TITLE_RE = re.compile(r"^#\s*SCRIPT\s*[—-]\s*(.+?)\s*$")


def ep_name(proj: Path) -> str:
    script = proj / "SCRIPT.md"
    if script.exists():
        for line in script.read_text(encoding="utf-8").splitlines():
            m = TITLE_RE.match(line)
            if m:
                return m.group(1)
    return proj.name


def guess_role(text: str, first: bool) -> str:
    if cm.COUNTER.match(text):
        return "标注"
    if cm.FACTISH_PATH.search(text) and not CJK.search(text):
        return "引用"
    if not CJK.search(text):
        return "代码" if len(text) >= 4 else "标注"
    if first:
        return "标题"
    return "要点"


def guess_src(text: str) -> str:
    """只给两件确定的事；其余交给 G11 红着，别猜。"""
    if cm.COUNTER.match(text):
        return "固定"
    if cm.FACTISH_PATH.fullmatch(text):
        return text                      # 屏上就是一条 `文件:行`，它自己就是出处
    if cm.FACTISH_DIGITS.search(text) or re.match(r"^\d+\S", text):
        return "?待填"
    return "文案"


def display_blocks(path: Path) -> list[str]:
    return cm.display_blocks_from_html(path)


def esc(text: str) -> str:
    return text.replace("|", "\\|")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    ap.add_argument("--out", default="CONTENT.md")
    ap.add_argument("--root", default="", help="核对根（引用 `文件:行` 相对它解析）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="目标已存在时覆盖")
    args = ap.parse_args()

    proj = Path(args.project).resolve()
    dest = (proj / args.out) if not Path(args.out).is_absolute() else Path(args.out)
    if dest.exists() and not args.force:
        print(f"✗ {dest} 已存在（要覆盖加 --force）。清单一旦建立就该由人维护，不该被脚本覆盖。")
        return 1

    frames = cm.html_frames(proj)
    if not frames:
        print(f"✗ {proj} 下没有 frames/frame-NN.html")
        return 2

    out: list[str] = [
        f"# CONTENT — {ep_name(proj)}",
        "",
        "> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**",
        "> 本文件由 `tools/content_bootstrap.py` 从现有 frame HTML 反向抽出，是**草稿**：",
        "> 文字已与 HTML 对齐，出处一列需要人工确认（`?待填` 的地方 G11 会红）。",
        "> 从此以后以本文件为准：改字先改这里，再让 HTML 跟上。",
    ]
    if args.root:
        out.append(f"> 核对根：{args.root}")
    out += [
        "> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`",
        "",
    ]

    titles = cm.html_title  # 每个 frame 自己的标题
    pending = 0
    for n, path in sorted(frames.items()):
        title = titles(path) or f"帧 {n}"
        out += [f"## F{n} {title}", "", "| id | 角色 | 屏上文字 | 出处 |", "|---|---|---|---|"]
        for i, text in enumerate(display_blocks(path), 1):
            src = guess_src(text)
            if src == "?待填":
                pending += 1
            out.append(f"| f{n:02d}-{i:02d} | {guess_role(text, i == 1)} | {esc(text)} | {src} |")
        out.append("")

    body = "\n".join(out)
    print(f"{'（dry-run）' if args.dry_run else ''}帧 {len(frames)} · 块 "
          f"{sum(len(cm.blocks_from_html(p)) for p in frames.values())} · 待填出处 {pending}")
    if args.dry_run:
        print("\n".join(out[:24]))
        return 0

    dest.write_text(body, encoding="utf-8")
    print(f"已写 {dest}")
    print("下一步：填掉 `?待填` 的出处（每条都是屏上的数字/代码/路径），然后跑 content_check.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
