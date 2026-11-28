#!/usr/bin/env python3
"""content_check.py — 屏上内容的闸门（G10 / G11）。

它回答的问题只有一个：**这一屏上出现的每个字，是不是都在清单上被确认过。**

  G10.extra    屏上有、清单没有   → HTML 里自己长出来一句没人确认过的话
  G10.missing  清单有、屏上没有   → 确认过的内容没上屏（漏做或做错）
  G10.frame    帧集合不一致       → 清单 / SCRIPT.md / frames/ 三边对不上
  G10.title    帧标题不一致
  G11.src      出处解析不到（路径不存在 / FACTS 行不存在 / 写法不认识）
  G11.value    数字与出处对不上（`采集:` 文件里找不到那个数）
  G11.fact     看起来是事实却标了「文案」

为什么不进 `make verify` 的 readonly 那一档：它要读 HTML 与外部核对根，比 en_check 慢
一个量级，但仍然是秒级。它挂在 chain 上，和 G1–G8 一起判。

用法：
    python3 ../../tools/content_check.py              # 报告
    python3 ../../tools/content_check.py --strict     # 任一不一致即返回 1
    python3 ../../tools/content_check.py --project <dir>

退出码：0 无 err；1 有 err（--strict）；没有 CONTENT.md 的工程直接跳过（opt-in）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import content_model as cm


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".", help="集工程目录（默认当前目录）")
    ap.add_argument("--strict", action="store_true", help="有 err 即返回 1")
    args = ap.parse_args()

    proj = Path(args.project).resolve()
    md = proj / "CONTENT.md"
    if not md.is_file():
        print(f"· {proj.name} 没有 CONTENT.md —— 跳过屏上内容闸门（清单是 opt-in 的）")
        return 0

    doc = cm.read(md)
    issues, text = cm.report(doc, proj)
    print(text)

    errs = sum(1 for i in issues if i.level == "err")
    if errs and args.strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
