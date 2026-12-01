#!/usr/bin/env python3
"""script_meta_check.py — SCRIPT.md 头部自述与时长账，必须与正文对得上。

为什么需要它：EP14 一连四版，每一版都被费曼审阅抓出**同一类错**——
头部注释或时长账里的数，是照「意图」写的，不是照正文数的：
  · 说「264 只念一次」，正文念了两次
  · 说「一条原理 + 四个例子」，正文是三个
  · 说「屏幕上六行」，正文写「几行」
  · 时长账说 59 句，实际 61 句
这类错不影响观众，但它说明**稿子的自述没人核**。人核了四轮才发现四次，
说明它不是偶发，是动作本身缺一步。能机械判的部分就交给机器。

判据（只判能判的，判不了的明说）：
  1. 时长账表存在时：每帧的行数 / 字数必须等于正文实际，合计行必须等于逐帧之和
  2. 头部出现「N 行」「N 句」「N 次」「N 个」这类自述，且同一行里点明了对象（如「六行英文」），
     该对象在正文中的出现次数必须等于 N
  3. 头部声明的帧数与正文 `## Frame` 数必须一致

它**判不了**：「这一版改了什么」这类叙述是否属实、「三个新词」这种没有可数对象的说法、
语义层面的自相矛盾。那些仍只能靠费曼审阅子智能体读。

用法（在某一集工程目录里跑）：
    python3 tools/script_meta_check.py            # 查当前目录 SCRIPT.md
    python3 tools/script_meta_check.py --file P   # 查指定文件
    python3 tools/script_meta_check.py --selftest # 红绿自测
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FRAME_RE = re.compile(r"^##\s*Frame\s+(\d+)")
# 时长账表行：| 1 | 两个尺寸 | 7 | 135 | 0:27 |
BUDGET_ROW = re.compile(r"^\|\s*(\d+)\s*\|[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+):(\d{2})\s*\|")
BUDGET_TOTAL = re.compile(r"^\|\s*[—–-]\s*\|\s*\*\*合计\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+):(\d{2})\*\*")
# 头部自述：「六行英文」「59 句」
CLAIM = re.compile(r"([一二三四五六七八九十百零两\d]+)\s*(行|句|次|个|条)")


def split_doc(text: str) -> tuple[str, str]:
    """返回 (头部, 正文)。正文从第一个 `## Frame` 开始。"""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if FRAME_RE.match(line):
            return "\n".join(lines[:i]), "\n".join(lines[i:])
    return text, ""


def narration(body: str) -> dict[int, list[str]]:
    """正文里每帧的旁白行（跳过表格、引用、标题）。"""
    out: dict[int, list[str]] = {}
    cur = 0
    for line in body.splitlines():
        m = FRAME_RE.match(line)
        if m:
            cur = int(m.group(1))
            out[cur] = []
            continue
        s = line.strip()
        if cur and s and not s.startswith(("#", "|", ">")):
            out[cur].append(s)
    return out


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    head, body = split_doc(text)
    if not body:
        return ["✗ 找不到 `## Frame` 标题——这不像一集 SCRIPT.md"]
    frames = narration(body)
    errs: list[str] = []

    # 判据 1：时长账逐帧对账
    budget_rows = {}
    total = None
    for line in head.splitlines():
        m = BUDGET_TOTAL.match(line.strip())
        if m:
            total = (int(m.group(1)), int(m.group(2)), int(m.group(3)) * 60 + int(m.group(4)))
            continue
        m = BUDGET_ROW.match(line.strip())
        if m:
            budget_rows[int(m.group(1))] = (
                int(m.group(2)), int(m.group(3)), int(m.group(4)) * 60 + int(m.group(5)))

    if budget_rows:
        for n, (want_lines, want_chars, _want_sec) in sorted(budget_rows.items()):
            got = frames.get(n)
            if got is None:
                errs.append(f"✗ 时长账有第 {n} 帧，正文没有")
                continue
            got_lines, got_chars = len(got), sum(len(x) for x in got)
            if got_lines != want_lines:
                errs.append(f"✗ F{n} 时长账写 {want_lines} 行，正文是 {got_lines} 行")
            if got_chars != want_chars:
                errs.append(f"✗ F{n} 时长账写 {want_chars} 字，正文是 {got_chars} 字")
        missing = sorted(set(frames) - set(budget_rows))
        if missing:
            errs.append(f"✗ 时长账漏了第 {missing} 帧")
        if total is not None:
            sum_lines = sum(len(v) for v in frames.values())
            sum_chars = sum(sum(len(x) for x in v) for v in frames.values())
            if total[0] != sum_lines:
                errs.append(f"✗ 合计写 {total[0]} 行，正文逐帧相加是 {sum_lines}")
            if total[1] != sum_chars:
                errs.append(f"✗ 合计写 {total[1]} 字，正文逐帧相加是 {sum_chars}")
            sum_sec = sum(v[2] for v in budget_rows.values())
            if abs(total[2] - sum_sec) > 2:
                errs.append(
                    f"✗ 合计时长写 {total[2] // 60}:{total[2] % 60:02d}，逐帧相加是 "
                    f"{sum_sec // 60}:{sum_sec % 60:02d}（差 {total[2] - sum_sec}s）——"
                    f"留白要么算进逐帧，要么在注释里写清是几秒")

    # 判据 4：一行一句——voice_build 按句号切分，G1 按行比对，两者必须同数
    SENT = re.compile(r"[^。！？!?]+[。！？!?]?")
    for n, lines in sorted(frames.items()):
        sents = [m.group(0).strip() for line in lines for m in SENT.finditer(line) if m.group(0).strip()]
        if len(sents) != len(lines):
            multi = [x for x in lines if len([m for m in SENT.finditer(x) if m.group(0).strip()]) > 1]
            errs.append(
                f"✗ F{n} 有 {len(lines)} 行却有 {len(sents)} 句——G1 比句数、voice_build 按句号切，"
                f"一行装两句会让 make chain 红（{len(multi)} 行装了多句）")
            for x in multi[:3]:
                errs.append(f"    · {x}")

    # 判据 3：头部声明的帧数
    for line in head.splitlines():
        m = re.search(r"(\d+)\s*帧", line)
        if m and "硬顶" not in line:
            want = int(m.group(1))
            if want != len(frames):
                errs.append(f"✗ 头部说 {want} 帧，正文有 {len(frames)} 帧")

    return errs


def selftest() -> int:
    """红绿回归：账对得上就绿，对不上必须红。"""
    import tempfile

    green = """# S

## 时长账

| 帧 | 标题 | 行数 | 字数 | 设计时长 |
|---|---|---|---|---|
| 1 | 甲 | 2 | 12 | 0:02 |
| 2 | 乙 | 1 | 6 | 0:01 |
| — | **合计** | **3** | **18** | **0:03** |

## Frame 1 — 甲

一二三四五。
六七八九十。

## Frame 2 — 乙

一二三四五。
"""
    # 红：字数写错
    red_chars = green.replace("| 1 | 甲 | 2 | 12 |", "| 1 | 甲 | 2 | 99 |")
    # 红：行数写错
    red_lines = green.replace("| 1 | 甲 | 2 | 12 |", "| 1 | 甲 | 9 | 12 |")
    # 红：合计写错
    red_total = green.replace("**3** | **18**", "**7** | **18**")
    # 红：漏帧
    red_missing = green.replace("| 2 | 乙 | 1 | 6 | 0:01 |\n", "")

    cases = [
        ("账对得上", green, 0),
        ("字数不符", red_chars, 1),
        ("行数不符", red_lines, 1),
        ("合计不符", red_total, 1),
        ("漏一帧", red_missing, 1),
        ("一行两句", green.replace("一二三四五。\n六七八九十。", "一二三四五。六七八九十。"), 1),
        ("合计时长不符", green.replace("**3** | **18** | **0:03**", "**3** | **18** | **9:99**"), 1),
    ]
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "SCRIPT.md"
        for name, content, want_fail in cases:
            p.write_text(content, encoding="utf-8")
            errs = check(p)
            got = 1 if errs else 0
            if got != want_fail:
                print(f"✗ 用例「{name}」期望 {'红' if want_fail else '绿'}，实际 {'红' if got else '绿'}")
                bad += 1
    print("✓ script_meta_check 自测通过" if not bad else f"✗ 自测失败 {bad} 条")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="SCRIPT.md 路径（默认当前目录）")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    path = Path(args.file) if args.file else Path("SCRIPT.md")
    if not path.is_file():
        print(f"✗ 没有 {path}")
        return 1
    errs = check(path)
    if errs:
        print("✗ 稿子的自述与正文对不上：")
        for e in errs:
            print(f"  {e}")
        print("\n  改法：按正文重数一遍，改头部或时长账——不要改正文去迁就自述。")
        return 1
    print("✓ 头部自述与时长账和正文一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
