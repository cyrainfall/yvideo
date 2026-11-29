#!/usr/bin/env python3
"""claim_check.py — 旁白里的"未证实社会证明"闸门。

为什么需要它：2026-11-28 写 EP07.1 第一稿时，开场句写成「上一集播完，被问得最多的是同一个
问题」。真实情况是**只有一个人问过**。这句话不是笔误，是一种很自然的坏习惯——给内容找一
个"观众要求"的理由，听起来更有必要。但它同时犯了三件事：说了假话、把一个人的问题说成群
体需求、并且这种假话无法被任何既有闸门发现（`en_check` 读发音、`polyphone_check` 读多音
字、G1–G8 读数据一致性，**没有一条读"这句话是不是真的"**）。

它只判词表，判不了真相。能机械判的那部分进这里，不能的留在 `FACTS.md` 与人的审稿里。

口径与 `en_check.py` 一致：**只扫帧内旁白行**（`## Frame N` 之后、下一处 `#` 之前），
不扫标题、引用块、表格、备注——这些是制作文档，不是播出内容。

用法：
    python3 tools/claim_check.py                    # 在工程目录里跑（读 SCRIPT.md）
    python3 tools/claim_check.py --file 某/SCRIPT.md
    python3 tools/claim_check.py --strict           # 命中即退出码 1（接进 make readonly）
    python3 tools/claim_check.py --selftest         # 规则自测（改词表就跑这个）

两档：
    !  阻断 —— 明确的社会证明措辞，出现即错
    ·  提示 —— 可能合法（例如"评论区有链接"），但要人确认它是不是事实
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FRAME_RE = re.compile(r"^##\s+Frame\s+(\d+)\s*[—-]\s*(.+?)\s*$")

# ── 词表 ────────────────────────────────────────────────
# 只收"声称有一群人"的措辞；不收"有人问"——那可能真的是一个人问过。
HARD = (
    "被问得最多",
    "问得最多",
    "被反复问",
    "很多人问",
    "不少人问",
    "观众都在问",
    "大家都在问",
    "后台收到",
    "私信里",
    "弹幕都在",
    "粉丝要求",
    "应观众要求",
)
# 可能合法，需要人确认：它是不是在描述一个我确实看见过的事实。
SOFT = (
    "评论区",
    "弹幕",
    "催更",
)


def narration_lines(text: str) -> list[tuple[int, str]]:
    """帧内旁白行：(帧号, 原文)。与 en_check.narration_lines 同口径。"""
    out: list[tuple[int, str]] = []
    frame = 0
    for line in text.splitlines():
        m = FRAME_RE.match(line)
        if m:
            frame = int(m.group(1))
            continue
        if line.startswith("#"):
            frame = 0
            continue
        body = line.strip()
        if frame and body:
            out.append((frame, body))
    return out


def scan(text: str) -> tuple[list[tuple[int, int, str, str]], list[tuple[int, int, str, str]]]:
    """返回 (阻断命中, 提示命中)，每项为 (行号, 帧号, 命中词, 原句)。"""
    hard_hits, soft_hits = [], []
    frame = 0
    for idx, line in enumerate(text.splitlines(), start=1):
        m = FRAME_RE.match(line)
        if m:
            frame = int(m.group(1))
            continue
        if line.startswith("#"):
            frame = 0
            continue
        if not frame or not line.strip():
            continue
        words = [w for w in HARD if w in line]
        # 去重：被更长命中包含的短词不再单独报（"被问得最多" ⊃ "问得最多"）
        words = [w for w in words if not any(w != o and w in o for o in words)]
        for word in words:
            hard_hits.append((idx, frame, word, line.strip()))
        for word in SOFT:
            if word in line:
                soft_hits.append((idx, frame, word, line.strip()))
    return hard_hits, soft_hits


def selftest() -> int:
    """词表自测：该拦的拦住，不该拦的别误报。"""
    must_hit = [
        "上一集播完，被问得最多的是同一个问题。",
        "很多人问，为什么这里要用类。",
        "应观众要求，这一集补上。",
    ]
    must_pass = [
        "上一集留了一个坑：位置，到底是什么。",
        "有人问过一个问题：位置到底是什么。",
        "评论区有本期工程文件。",   # 提示档，不在阻断档
    ]
    bad = 0
    for line in must_hit:
        hard, _ = scan(f"## Frame 1 — 自测\n{line}\n")
        if not hard:
            print(f"✗ 漏拦：{line}")
            bad += 1
    for line in must_pass:
        hard, _ = scan(f"## Frame 1 — 自测\n{line}\n")
        if hard:
            print(f"✗ 误报：{line}")
            bad += 1
    print("✓ claim_check 自测通过" if not bad else f"✗ 自测失败 {bad} 条")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="SCRIPT.md 路径（默认 ./SCRIPT.md）")
    ap.add_argument("--strict", action="store_true", help="命中即退出码 1")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    path = Path(args.file) if args.file else Path("SCRIPT.md")
    if not path.exists():
        print(f"✗ 找不到 {path}")
        return 2 if args.strict else 0

    text = path.read_text()
    hard, soft = scan(text)

    for idx, frame, word, line in hard:
        print(f"✗ {path}:{idx}（F{frame}）未证实的社会证明「{word}」")
        print(f"   {line}")
        print("   改写：删掉「有多少人在问」，只留问题本身——「上一集留了一个坑：……」。")
    for idx, frame, word, line in soft:
        print(f"· {path}:{idx}（F{frame}）确认一下「{word}」是不是你看见过的事实")
        print(f"   {line}")

    if not hard and not soft:
        print(f"✓ 断言闸门：{path} 没有未证实的社会证明")
        return 0
    if hard:
        print(f"\n✗ {len(hard)} 条阻断（旁白只能陈述能对账的事实；见 FACTS.md）")
        return 1 if args.strict else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
