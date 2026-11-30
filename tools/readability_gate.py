#!/usr/bin/env python3
"""readability_gate.py — 「这一版稿子，外人读得懂吗」的唯一记录方式。

为什么需要它：SCRIPT.md 定稿后、人签 `make script-approve` 前，最该做的一件事是
**用没写过代码的人的耳朵听一遍**。这件事以前靠 agent 自觉——想到了就做，没想到就
一路顺跑到配音、渲染、发布，然后在评论区才发现「看不懂」。

费曼的判据只有一条：**讲不明白，就是没搞明白**。所以这一步不是润色，是审阅：
逐帧问「一个没写过代码的人，听到这句会卡在哪」。

它是链路上的硬闸（和 script_lock 同一套做法）：

    make readability-stub   生成 READABILITY.md 骨架（带当前 SCRIPT 指纹与四道必答题）
    （agent 用 /feynman-perspective 子智能体填它）
    make readability-check  判据：文件在不在、是不是审的**现在这一版**、章节齐不齐
    make script-approve     前置 readability-check —— 没审过，人不签，也不许往下走

它判不了的事：审阅本身好不好、是不是真的站在外行角度。工具能判的只有
「有没有审」「审的是不是这一版」「四道必答题有没有答」。判断力只能靠审阅者。

用法：
    python3 tools/readability_gate.py check      # 闸门用：不过 → 退出 1
    python3 tools/readability_gate.py status     # 人看的状态
    python3 tools/readability_gate.py stub       # 写骨架（已存在则拒绝覆盖）
    python3 tools/readability_gate.py prompt     # 打印要给子智能体的整段指令
"""
from __future__ import annotations

import argparse
import re
import sys
from hashlib import sha256
from pathlib import Path

DOC = "READABILITY.md"
SCRIPT = "SCRIPT.md"
SHA_RE = re.compile(r"审阅对象\s*[:：]\s*SCRIPT\.md\s*@\s*([0-9a-f]{10,64})")

# 四道必答题 —— 缺一条就说明这次审阅没有照着费曼的判据走
SECTIONS = [
    ("结论", r"^##+\s*结论", "一句话说清：外行听完整片，能复述出什么"),
    ("逐帧卡点", r"^##+\s*逐帧", "每帧至少一句：一个没写过代码的人会卡在哪个词上"),
    ("三个必答", r"^##+\s*三个必答", "命名≠理解 / 演示>论证 / 术语预算，逐条给判据"),
    ("改稿建议", r"^##+\s*改稿建议", "具体到句子：删哪句、换成什么、为什么"),
    ("边界", r"^##+\s*(我不确定的|边界)", "主动写出这次审阅判不了的地方"),
]


def find_project(project: str) -> Path:
    if project:
        p = Path(project).resolve()
        if (p / SCRIPT).is_file():
            return p
        raise SystemExit(f"✗ {project} 里没有 {SCRIPT}")
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / SCRIPT).is_file():
            return d
    raise SystemExit("✗ 当前目录及其上级都没有 SCRIPT.md（请在某一集的工程目录里跑）")


def script_sha(proj: Path) -> str:
    return sha256((proj / SCRIPT).read_bytes()).hexdigest()[:10]


def stub_text(proj: Path) -> str:
    sha = script_sha(proj)
    script = (proj / SCRIPT).read_text(encoding="utf-8")
    frames = re.findall(r"^##\s*Frame\s+(\d+)\s*[—-]\s*(.+?)\s*$", script, re.M)
    listing = "\n".join(f"- F{n} {title}" for n, title in frames) or "- （SCRIPT 里没有帧标题）"
    return f"""# READABILITY — {proj.name} 费曼审阅

审阅对象：SCRIPT.md @ {sha}

> 这一页由**子智能体**用 `/feynman-perspective` 写成，人只判它说得对不对。
> 改一句 SCRIPT.md，这里的指纹就对不上，`make readability-check` 立刻红——必须重审。
> 章节标题别改名：闸门按这四段判「有没有真的审过」。

## 结论

（一句话：一个没写过代码的人，听完整片能复述出什么。复述不出来就是没讲明白。）

## 逐帧卡点

{listing}

（逐帧写：这句里哪个词会让外行停住？他停住之后还能不能跟上后面那句？）

## 三个必答

1. **命名 ≠ 理解**：屏幕上这些标识符，是在解释机制，还是在报菜名？删掉它，这句还成立吗？
2. **演示 > 论证**：哪一处只有断言、没有让人当场看见的东西？本集有没有可做却没做的实验？
3. **术语预算**：这一集引入了几个新词？超过三个，观众回家还能复述几个？

## 改稿建议

（具体到句子：哪一行删、哪一行换成什么、为什么。没有要改的就写「无需改稿」并说明理由。）

## 我不确定的

（这次审阅判不了什么：观众画像、画面与旁白的配合、配音语气。写出来比装作没看见好。）
"""


def prompt_text(proj: Path) -> str:
    sha = script_sha(proj)
    return f"""# 给子智能体的指令（直接整段发出去）

调用 `subagent`，把下面这段作为 prompt。它不共享你的上下文，所以路径要给全。

---

请用 `/feynman-perspective` 技能审阅这一集的旁白稿，判断**没写过代码的人能不能看懂**。

稿子：`{proj / SCRIPT}`
骨架：`{proj / DOC}`（已生成，按它的章节填，不要改章节标题）
其它可读的上下文：`{proj / 'BRIEF.md'}`、`{proj / 'STORYBOARD.md'}`、`{proj / 'FACTS.md'}`

要求：

1. 先把 SCRIPT.md 从头读一遍，**逐句**问：「一个没写过代码的人，听到这句会卡在哪？」
2. 用费曼的判据，不要用编辑的判据。核心三条：
   - **命名 ≠ 理解**：屏上的标识符是在解释机制，还是只是让它看起来专业？
   - **演示 > 论证**：哪里只有断言、没有让人当场看见的东西？
   - **术语预算**：一集引入几个新词？超过三个，观众回家还能复述几个？
3. 每条批评都要**落到具体那一行**，并给出替换句。不许写「建议更通俗一点」这种话。
4. 主动写出你判不了的东西（观众画像、画面配合、配音语气）。
5. 如果稿子确实好，就说好，不要为了凑建议而编。但也不许客气——该说「这句是报菜名」就说。

产出：直接覆写 `{proj / DOC}`，保留第一行的 `审阅对象：SCRIPT.md @ {sha}`。
写完后跑 `python3 tools/readability_gate.py check` 确认闸门是绿的。
"""


def check(proj: Path) -> tuple[bool, list[str]]:
    doc = proj / DOC
    if not doc.is_file():
        return False, [f"没有 {DOC}——SCRIPT 定稿后必须先用 /feynman-perspective 子智能体审阅一次",
                       f"  下一步：make readability-stub && make readability"]
    text = doc.read_text(encoding="utf-8")
    issues: list[str] = []

    want = script_sha(proj)
    m = SHA_RE.search(text)
    if not m:
        issues.append(f"{DOC} 第一行缺 `审阅对象：SCRIPT.md @ <sha>`——闸门无法判断审的是哪一版")
    elif m.group(1)[:10] != want:
        issues.append(f"{DOC} 审的是 SCRIPT.md @ {m.group(1)[:10]}，现在是 @ {want}"
                      f"——改过稿，审阅已作废，重新审一次")

    for _, pat, why in SECTIONS:
        if not re.search(pat, text, re.M):
            issues.append(f"{DOC} 缺章节「{why}」")

    # 改稿建议不能是空壳
    body = re.split(r"^##+\s*改稿建议", text, maxsplit=1, flags=re.M)
    if len(body) == 2:
        tail = re.split(r"^##+\s", body[1], maxsplit=1, flags=re.M)[0]
        substance = [l for l in tail.splitlines() if l.strip() and not l.strip().startswith(("（", "("))]
        if not substance:
            issues.append(f"{DOC} 的「改稿建议」还是空骨架——要么写具体建议，要么写「无需改稿」并说明")

    return not issues, issues


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "status", "stub", "prompt"])
    ap.add_argument("--project", default="")
    args = ap.parse_args()
    proj = find_project(args.project)
    doc = proj / DOC

    if args.cmd == "stub":
        if doc.exists():
            print(f"✗ {DOC} 已存在——审阅结果不该被骨架覆盖。要重审就先删它。")
            return 1
        doc.write_text(stub_text(proj), encoding="utf-8")
        print(f"✓ 写了 {doc}")
        print(f"  审阅对象：SCRIPT.md @ {script_sha(proj)}")
        print("  下一步：make readability   # 打印给子智能体的整段指令")
        return 0

    if args.cmd == "prompt":
        print(prompt_text(proj))
        return 0

    ok, issues = check(proj)
    if args.cmd == "status":
        print(f"{'✓ 审阅有效' if ok else '✗ 审阅缺失或已作废'}：{proj.name}")
        print(f"  SCRIPT.md @ {script_sha(proj)}")
        if doc.exists():
            m = SHA_RE.search(doc.read_text(encoding="utf-8"))
            if m:
                print(f"  {DOC} @ {m.group(1)[:10]}")
        for i in issues:
            print(f"  ✗ {i}")
        return 0

    if not ok:
        print("✗ 费曼审阅闸门没过：")
        for i in issues:
            print(f"  ✗ {i}")
        return 1
    print(f"✓ 费曼审阅有效：{DOC} 审的就是当前 SCRIPT.md @ {script_sha(proj)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())