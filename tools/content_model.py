#!/usr/bin/env python3
"""content_model.py — 「这一屏上要播什么字」的唯一载体。

为什么单独立一个文件：屏上文字以前只存在于 frame-NN.html 里。想确认"这一屏会播什么"，
只能等 HTML 写完、再等快照/渲染出来看——而那时版式、动画、锚点都已经压在那些字上了。
改一个字要顺带重排版式、重设锚点、重跑 check。内容定得越晚，代价越大一个量级。

所以内容必须先有一个 HTML 之外的载体：CONTENT.md。它是上游，HTML 是下游。

    CONTENT.md  人写、人确认     「这一屏出现哪些字，每个字的出处」
    frame HTML  版式与动画       字从清单来，不许自己长出来
    index.html  时间轴           G5 管

本模块只做三件事，给 check / bootstrap / scaffold 共用：

    1. 读 CONTENT.md            read()
    2. 从 frame HTML 抽屏上文字  blocks_from_html()
    3. 对账                     check()

对账口径（NFKC + 去空白 + 去块首尾装饰符）：
    屏上文字只按"字符内容"对，不按排版对。`248` 与 `<b>248</b>` 是同一个字；
    `·它没有内核` 与 `它没有内核` 也是同一个字（`·` 是装饰符，不是内容）。

    ⚠ 不做标点宽松：「容忍标点差异」会同时容忍 `bash-local` → `bash local`，
      而那恰恰是最该抓住的一种错。宁可让人在清单里照抄标点。

跳过 [data-layout-ignore] 子树：那是 HyperFrames 的版式豁免标记，实践中只用在
每帧相同的那条版记（`拆开 DSH / EP.07`）。全片固定的模板件不该进内容清单——
它进清单只会让 141 条真内容被 7 条噪音稀释。
"""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

# ── 常量 ────────────────────────────────────────────────

ROLES = ("版记", "标题", "副标", "要点", "数据", "代码", "引用", "图例", "金句", "判据", "标注")

SKIP_TAGS = {"style", "script", "head", "title"}
BLOCK_TAGS = {"div", "p", "section", "li", "h1", "h2", "h3", "h4"}
DECO = "·×←→•"          # 块首尾的装饰字符，不算内容

FRAME_RE = re.compile(r"^##+\s+(?:Frame\s+|F)(\d+)\b\s*[—\-·:：]?\s*(.*?)\s*$")
COVER_RE = re.compile(r"^##+\s*封面\s*$")
ROOT_RE = re.compile(r"核对根\s*[:：]\s*(\S+)")
DECL_RE = re.compile(r"出处写法\s*[:：]\s*(.*)$")

# 「看起来是事实」——这类块不许挂 `文案`
FACTISH_DIGITS = re.compile(r"\d{2,}")
FACTISH_PATH = re.compile(r"[\w./@-]+\.(?:ts|tsx|js|json|md|yml|yaml)(?::\d+)")
COUNTER = re.compile(r"^[\d\s.,:/\-—+%×xX|]+$")     # 纯计数/页码/分数/百分比

# 已知的逃逸口：一个**裸数字**块（如屏上只有一个 `248`）可以标 `固定` 而不给出处。
# 这是有意的：计数列、页码、`01/07` 这类东西混在正文里，机器分不出"事实数字"和"序号"。
# 代价写在这里而不是藏起来：裸数字必须由人明确标成 `固定`，而 `固定` 的语义是
# 「模板件，不承载事实」——把 248 写成裸数字再标 固定，是人在清单上撒了谎，
# 闸门抓不住撒谎，只抓得住不一致。EP07 的 248 出现在「248 条配置条目（本机运行中）」里，
# 不是裸数字，所以走的是 `采集:` 回链。

SRC_PREFIX = ("采集:", "生成:", "文件:")
SRC_PLAIN = ("文案", "固定")

# 出处里写的路径，按这个顺序找
def search_roots(proj: Path) -> list[Path]:
    repo = Path(__file__).resolve().parent.parent
    cands = [proj, proj.parent, proj.parent.parent, repo]
    out: list[Path] = []
    for c in cands:
        try:
            c = c.resolve()
        except OSError:
            continue
        if c.is_dir() and c not in out:
            out.append(c)
    return out


# ── 归一化 ──────────────────────────────────────────────

def norm(text: str) -> str:
    """对账口径：字符内容相等即可，排版差异不算差异。"""
    t = unicodedata.normalize("NFKC", text)
    t = re.sub(r"\s+", "", t)
    t = t.replace("*", "")          # `*强调*` 是标记，不是屏上的字
    return t.strip(DECO)


# ── 数据结构 ────────────────────────────────────────────

@dataclass
class Row:
    id: str
    role: str
    text: str
    src: str
    line: int = 0
    section: str = "frame"        # "frame" | "cover"

    @property
    def key(self) -> str:
        return norm(self.text)


@dataclass
class Frame:
    n: int
    title: str
    rows: list[Row] = field(default_factory=list)


@dataclass
class Doc:
    path: Path
    root: Path | None = None
    frames: dict[int, Frame] = field(default_factory=dict)

    @property
    def rows(self) -> list[Row]:
        return [r for f in self.frames.values() for r in f.rows]


@dataclass
class Issue:
    level: str          # "err" | "warn"
    code: str           # G10.extra / G11.src / ...
    msg: str

    def __str__(self) -> str:
        mark = "✗" if self.level == "err" else "⚠"
        return f"{mark} {self.code} {self.msg}"


# ── 读 CONTENT.md ───────────────────────────────────────

def _cells(line: str) -> list[str]:
    """拆表格行，支持 `\\|` 转义。"""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [c.replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", body)]


def read(path: Path) -> Doc:
    doc = Doc(path=path)
    cur: Frame | None = None
    for no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()

        if cur is None:
            m = ROOT_RE.search(line)
            if m:
                doc.root = Path(m.group(1)).expanduser()

        if COVER_RE.match(line):
            cur = Frame(n=0, title="封面")
            doc.frames[0] = cur
            continue

        m = FRAME_RE.match(line)
        if m:
            n = int(m.group(1))
            cur = Frame(n=n, title=m.group(2))
            doc.frames[n] = cur
            continue
        if line.startswith("#") and not line.startswith("##"):
            cur = None
            continue

        if cur is None or not line.startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) < 4 or cells[0] in ("id", "") or set(cells[0]) <= set("-: "):
            continue
        doc.frames[cur.n].rows.append(
            Row(id=cells[0], role=cells[1], text=cells[2], src=cells[3], line=no,
                section="cover" if cur.n == 0 else "frame"))
    return doc


# ── 从 frame HTML 抽屏上文字 ─────────────────────────────

class _TextBlocks(HTMLParser):
    def __init__(self, display: bool = False) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool]] = []   # (tag, 在 layout-ignore 内)
        self.runs: list[str] = []
        self.buf = ""
        self.display = display

    def handle_starttag(self, tag, attrs):
        self.stack.append((tag, "data-layout-ignore" in dict(attrs)))

    def handle_endtag(self, tag):
        if tag in BLOCK_TAGS:
            self.flush()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_startendtag(self, tag, attrs):
        if tag == "br":
            self.flush()

    def handle_data(self, data):
        if any(t in SKIP_TAGS or ign for t, ign in self.stack):
            return
        self.buf += data

    def flush(self):
        if self.display:
            # 写给人看：只压空白、去首尾装饰符，全角标点原样保留
            text = re.sub(r"\s+", " ", self.buf).strip().strip(DECO).strip()
        else:
            text = norm(self.buf)
        self.buf = ""
        if text:
            self.runs.append(text)


def blocks_from_html(path: Path) -> list[str]:
    """frame HTML → 屏上文字块（归一化后，用于对账；按出现顺序）。"""
    p = _TextBlocks()
    p.feed(path.read_text(encoding="utf-8"))
    p.flush()
    return p.runs


def display_blocks_from_html(path: Path) -> list[str]:
    """frame HTML → 屏上文字块（保留全角标点，用于写进 CONTENT.md）。"""
    p = _TextBlocks(display=True)
    p.feed(path.read_text(encoding="utf-8"))
    p.flush()
    return p.runs


FRAME_DIRS = ("frames", "compositions/frames")


def html_frames(proj: Path) -> dict[int, Path]:
    """帧号 → frame HTML 路径。帧号取自文件名 `frame-NN.html`。

    两处都认：老集把帧放在 `frames/`，模板工程的 index.html 指向
    `compositions/frames/`（HyperFrames 的组合目录约定）。
    """
    out: dict[int, Path] = {}
    files = [p for d in FRAME_DIRS for p in (proj / d).glob("frame-*.html")]
    for p in sorted(files):
        m = re.match(r"frame-(\d+)\.html$", p.name)
        if m:
            out[int(m.group(1))] = p
    return out


def html_title(path: Path) -> str:
    """`<title>frame-06 · 五种挂法，选错要重写</title>` → 标题部分。"""
    m = re.search(r"<title>(.*?)</title>", path.read_text(encoding="utf-8"), re.S)
    if not m:
        return ""
    t = m.group(1).strip()
    t = re.sub(r"^frame-\d+\s*[·:：]\s*", "", t)
    return t


# ── 上游：SCRIPT.md / STORYBOARD.md 的帧标题 ────────────

def script_titles(proj: Path) -> dict[int, str]:
    """SCRIPT.md → {帧号: 标题}。与 voice_build / gate_chain 的切分约定一致。"""
    path = proj / "SCRIPT.md"
    if not path.exists():
        return {}
    out: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = FRAME_RE.match(line)
        if m:
            out[int(m.group(1))] = m.group(2)
    return out


def script_h1(proj: Path) -> str:
    """`# SCRIPT — 拆开 DSH · EP07《接缝》` 里的剧集名。封面主标题常直接用它。"""
    path = proj / "SCRIPT.md"
    if not path.exists():
        return ""
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#\s*SCRIPT\s*[—-]\s*(.+?)\s*$", line)
        if m:
            return m.group(1)
    return ""


def storyboard_titles(proj: Path) -> dict[int, str]:
    """STORYBOARD.md 的 `### F1 两百个插件的秩序` → {帧号: 标题}。"""
    path = proj / "STORYBOARD.md"
    if not path.exists():
        return {}
    out: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^###\s+F(\d+)\s*[—\-·:：]?\s*(.+?)\s*$", line)
        if m:
            out[int(m.group(1))] = m.group(2)
    return out


# ── 出处核验 ────────────────────────────────────────────

def _resolve(rel: str, roots: list[Path]) -> Path | None:
    p = Path(rel).expanduser()
    if p.is_absolute():
        return p if p.exists() else None
    for r in roots:
        cand = r / rel
        if cand.exists():
            return cand
    return None


def _fac_table(path: Path, table: str) -> list[list[str]]:
    """FACTS.md 里 `## 表 X` 之后的第一张表的数据行。"""
    rows: list[list[str]] = []
    inside = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("##"):
            inside = bool(re.match(rf"^##+\s*表\s*{table}\b", line))
            continue
        if not inside or not line.startswith("|"):
            continue
        cells = _cells(line)
        if not cells or set(cells[0]) <= set("-: ") or cells[0] in ("上屏断言", "注册形态"):
            continue
        rows.append(cells)
    return rows


def _refs(src: str) -> list[str]:
    """`文件:a.ts:12;b.ts:9` → ["a.ts:12", "b.ts:9"]。分号是唯一的多引用分隔符
    （逗号留给行号表：`:30-32,64-66`）。"""
    body = src
    for pre in ("文件:", "采集:", "生成:"):
        if body.startswith(pre):
            body = body[len(pre):]
            break
    return [x.strip() for x in body.split(";") if x.strip()]


def _file_line(ref: str) -> tuple[str, str] | None:
    """`path:12-14,20` → (path, "12-14,20")。行号段整体当字符串，不逐个核。"""
    m = re.match(r"^(.+?):([\d,\-\s]+)$", ref)
    return (m.group(1), m.group(2).strip()) if m else None


def _line_text(path: Path, spec: str) -> str | None:
    """取 `12` 或 `12-14` 的第一行文本；找不到行返回 None。"""
    n = int(re.match(r"(\d+)", spec).group(1))
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return None
    return lines[n - 1] if 1 <= n <= len(lines) else None


def check_src(row: Row, doc: Doc, proj: Path) -> list[Issue]:
    """G11：出处必须能解析、能回链；事实类不许挂 `文案`；屏上代码必须是仓库原文。"""
    src = row.src.strip()
    where = f"F·{row.id}「{row.text[:24]}」"
    if not src or src in ("?", "待填", "?待填"):
        return [Issue("err", "G11.src", f"{where} 没有出处（`?待填` 是给人填的，不是通过值）")]

    # 标注 = 编号 / 页码 / 计数，天然不承载事实，免事实判定
    factish = row.role != "标注" and bool(
        FACTISH_DIGITS.search(row.text) or FACTISH_PATH.search(row.text))

    if src.startswith("自有:"):
        if row.section != "cover":
            return [Issue("err", "G11.src", f"{where} `自有:` 只能用在封面行——正文里的事实必须可回链")]
        return []

    if src in SRC_PLAIN:
        if src == "固定":
            if len(row.text) > 24:
                return [Issue("warn", "G11.src",
                              f"{where} 有 {len(row.text)} 字却标「固定」——固定是模板件，长句应该给出处")]
            return []
        if COUNTER.match(row.text):
            return []
        if factish:
            return [Issue("err", "G11.fact",
                          f"{where} 看起来是事实（数字/路径），却标了「文案」——给出处，或改写成非事实表述")]
        return []

    if src.startswith("FACTS:"):
        m = re.match(r"FACTS[:：]\s*([A-Za-z])\s*/\s*(\d+)$", src)
        if not m:
            return [Issue("err", "G11.src", f"{where} 出处写法不认识：{src}（应为 FACTS:表/行，如 FACTS:A/3）")]
        facts = proj / "FACTS.md"
        if not facts.exists():
            return [Issue("warn", "G11.src", f"{where} 指向 FACTS 表 {m.group(1)}，但本集没有 FACTS.md")]
        rows = _fac_table(facts, m.group(1))
        idx = int(m.group(2))
        if not 1 <= idx <= len(rows):
            return [Issue("err", "G11.src",
                          f"{where} FACTS:{m.group(1)}/{idx} 不存在（该表只有 {len(rows)} 行）")]
        return []

    roots = search_roots(proj) + ([doc.root] if doc.root else [])

    for pre in ("采集:", "生成:"):
        if src.startswith(pre):
            refs = _refs(src)
            if not refs:
                return [Issue("err", "G11.src", f"{where} {pre} 后面是空的")]
            issues: list[Issue] = []
            for ref in refs:
                fl = _file_line(ref)
                rel, spec = (fl[0], fl[1]) if fl else (ref, "")
                hit = _resolve(rel, roots)
                if hit is None:
                    issues.append(Issue("err", "G11.src", f"{where} 出处不存在：{rel}"))
                    continue
                if pre == "采集:":
                    digits = re.findall(r"\d{2,}", row.text)
                    blob = hit.read_text(encoding="utf-8", errors="ignore")
                    miss = [d for d in digits if d not in blob]
                    if miss:
                        issues.append(Issue("err", "G11.value",
                                            f"{where} 屏上是 {miss}，但出处 {rel} 里找不到——数字和出处对不上"))
                elif spec:
                    want = _line_text(hit, spec)
                    shown = re.sub(r"^\d+", "", row.text)
                    shown = re.split(r"[…\.]{2,}", shown)[0]
                    if want is not None and norm(shown) and not norm(want).startswith(norm(shown)):
                        issues.append(Issue("err", "G11.code",
                                            f"{where} 屏上代码与原文不符\n      "
                                            f"屏上: {norm(shown)}\n      原文: {norm(want)}"))
            return issues

    if src.startswith("文件:"):
        issues = []
        for ref in _refs(src):
            fl = _file_line(ref)
            rel, spec = (fl[0], fl[1]) if fl else (ref, "")
            hit = _resolve(rel, roots)
            if hit is None:
                if doc.root is not None and not doc.root.exists():
                    issues.append(Issue("warn", "G11.src", f"{where} 核对根不存在（{doc.root}），外部引用未核"))
                else:
                    issues.append(Issue("err", "G11.src", f"{where} 引用文件不存在：{rel}"))
                continue
            if spec and row.role == "代码":
                want = _line_text(hit, spec)
                shown = re.split(r"[…\.]{2,}", re.sub(r"^\d+", "", row.text))[0]
                if want is not None and norm(shown) and not norm(want).startswith(norm(shown)):
                    issues.append(Issue("err", "G11.code",
                                        f"{where} 屏上代码与原文不符\n      "
                                        f"屏上: {norm(shown)}\n      原文: {norm(want)}"))
        return issues

    m = re.match(r"^(.+?):([\d,\-\s]+)$", src)
    if m:
        rel = m.group(1)
        if doc.root is None:
            return [Issue("warn", "G11.src",
                          f"{where} 引用了 {src}，但 CONTENT.md 没写 `核对根：`，外部引用未核")]
        hit = _resolve(rel, [doc.root] + roots)
        if hit is None:
            if not doc.root.exists():
                return [Issue("warn", "G11.src", f"{where} 核对根不存在（{doc.root}），外部引用未核")]
            return [Issue("err", "G11.src", f"{where} 引用文件不存在：{rel}（核对根 {doc.root}）")]
        return []

    return [Issue("err", "G11.src",
                  f"{where} 出处写法不认识：{src}"
                  f"（可用 文案 / 固定 / FACTS:表/行 / 采集:路径 / 生成:路径 / 文件:行）")]


# ── 对账 ────────────────────────────────────────────────

def check(doc: Doc, proj: Path | None = None) -> list[Issue]:
    """G10（清单 ↔ HTML）与 G11（出处回链）全量对账。"""
    proj = proj or doc.path.parent
    issues: list[Issue] = []

    # G9：确认的是不是当前这一版。改稿自动作废——这是「确认」唯一有意义的地方。
    state, lock = lock_state(proj, doc.path)
    if state == "stale":
        issues.append(Issue("err", "G9.stale",
                            f"清单在 {lock.get('by', '?')} 确认（{lock.get('at', '?')}）之后被改过了，"
                            f"确认已作废——改完重新 make content-approve"))
    elif state == "none":
        issues.append(Issue("warn", "G9.none",
                            "这份清单还没被确认过（make content-approve）——页面上的字还没有人签字"))

    for row in doc.rows:
        if row.role and row.role not in ROLES:
            issues.append(Issue("err", "G10.role", f"F·{row.id} 角色「{row.role}」不在表内：{'/'.join(ROLES)}"))
        if "**" in row.text:
            issues.append(Issue("warn", "G10.md", f"F·{row.id} 文字里有 `*`——强调是版式，清单里只写纯文本"))
        issues += check_src(row, doc, proj)

    # 重复（逐帧判：同一句在两帧重复是正常的，EP07 的 cordis 报错句就出现两次）
    for n, fr in sorted(doc.frames.items()):
        seen: dict[str, str] = {}
        for row in fr.rows:
            if not row.key:
                continue
            if row.key in seen and row.role not in ("代码", "标注", "图例"):
                issues.append(Issue("err", "G10.dup",
                                    f"F{n}·{row.id} 与 {seen[row.key]} 文字相同（同一帧里说两遍，确认是有意的）"))
            seen.setdefault(row.key, row.id)

    # 帧集合：清单 / SCRIPT / HTML
    frames_html = html_frames(proj)
    titles = script_titles(proj)
    body = {n: f for n, f in doc.frames.items() if n != 0}
    if frames_html:
        only_md = sorted(set(body) - set(frames_html))
        only_html = sorted(set(frames_html) - set(body))
        for n in only_md:
            issues.append(Issue("err", "G10.frame", f"清单有 F{n}，frames/ 里没有 frame-{n:02d}.html"))
        for n in only_html:
            issues.append(Issue("err", "G10.frame", f"frames/ 里有 frame-{n:02d}.html，清单没有 F{n}"))
    if titles:
        for n in sorted(set(body) & set(titles)):
            a, b = norm(doc.frames[n].title), norm(titles[n])
            if a and b and a != b:
                issues.append(Issue("err", "G10.title",
                                    f"F{n} 标题不一致\n      清单: {doc.frames[n].title}\n      SCRIPT: {titles[n]}"))
        only_md = sorted(set(body) - set(titles))
        for n in only_md:
            issues.append(Issue("err", "G10.frame", f"清单有 F{n}，SCRIPT.md 里没有这一帧"))

    # 正文对账：多集 / 少集
    for n, fr in sorted(body.items()):
        html = frames_html.get(n)
        if html is None:
            continue
        got = blocks_from_html(html)
        shown = display_blocks_from_html(html)   # 报错里给人看原样的全角标点
        want = [(r, r.key) for r in fr.rows if r.key]

        pool: dict[str, int] = {}
        for i, t in enumerate(got):
            pool[t] = i

        left_md: list[Row] = []
        matched: set[int] = set()
        for row, key in want:
            hits = [i for i, t in enumerate(got) if t == key and i not in matched]
            if hits:
                matched.add(hits[0])
            else:
                left_md.append(row)
        left_html = [(i, t) for i, t in enumerate(got) if i not in matched]

        for row in left_md:
            near = _near(row.key, [t for _, t in left_html])
            hint = f"\n      HTML 里最像的是：{near}" if near else ""
            issues.append(Issue("err", "G10.missing",
                                f"F{n}·{row.id} 清单有、屏上没有：「{row.text[:40]}」{hint}"))
        for i, t in left_html:
            near = _near(t, [r.key for r in left_md])
            hint = f"\n      清单里最像的是：{near}" if near else ""
            raw = shown[i] if i < len(shown) else t
            issues.append(Issue("err", "G10.extra",
                                f"F{n} 屏上有、清单没有：「{raw[:40]}」——先加到清单里确认，再上屏{hint}"))

    issues += check_cover(doc, proj)
    return issues


COVER_LAYOUT = "publish/cover-overlay.html"
PLACEHOLDER = re.compile(r"\{\{([\w.-]+)\}\}")
IDENT = re.compile(r"[A-Za-z@][\w.@/\-]{3,}")


def infer_ep(proj: Path) -> str | None:
    m = re.match(r"^ep(\d+)", proj.name)
    if m:
        return f"ep{int(m.group(1)):02d}"
    nums = set()
    for p in (proj / "publish").glob("ep*"):
        n = re.match(r"^ep(\d+)", p.name)
        if n:
            nums.add(int(n.group(1)))
    return f"ep{max(nums):02d}" if nums else None


def cover_paths(proj: Path) -> tuple[Path | None, Path | None]:
    """(版式, 生成物)。版式是设计资产，生成物是清单渲染出来的那一份。"""
    layout = proj / COVER_LAYOUT
    ep = infer_ep(proj)
    gen = proj / "renders" / f"{ep}-cover.html" if ep else None
    return (layout if layout.is_file() else None,
            gen if gen and gen.is_file() else None)


def check_cover(doc: Doc, proj: Path) -> list[Issue]:
    """G12：封面上的字也得来自清单，而且不能说出正片里没有的事实。"""
    fr = doc.frames.get(0)
    if fr is None:
        return []
    layout, gen = cover_paths(proj)
    issues: list[Issue] = []
    if layout is None and gen is None:
        return [Issue("warn", "G12.cover",
                      "清单有 `## 封面`，但找不到封面叠字层（publish/cover-overlay.html）")]

    ids = {r.id for r in fr.rows}

    # 版式 → 清单：每个占位符都得有对应的字，每块字都得有槽
    if layout is not None:
        text = layout.read_text(encoding="utf-8")
        holder = set(PLACEHOLDER.findall(text))
        if holder:
            for i in sorted(ids - holder):
                issues.append(Issue("err", "G12.layout",
                                    f"封面·{i} 清单有这块字，但版式里没有它的槽（{{{{{i}}}}}）——"
                                    f"字没地方放，等于不会上封面"))
            for h in sorted(holder - ids):
                issues.append(Issue("err", "G12.layout",
                                    f"版式里有槽 {{{{{h}}}}}，清单 `## 封面` 里没有这块字"))
            if gen is None:
                issues.append(Issue("warn", "G12.cover",
                                    "叠字层还没生成（make cover）——现在只有版式在，字还没填进去"))

    # 版式里只有槽位时，字还没填进去——对账要看生成物，不能拿槽位当文案
    slots_only = layout is not None and bool(PLACEHOLDER.search(layout.read_text(encoding="utf-8")))
    target = gen if gen else (None if slots_only else layout)
    if target is not None:
        got = blocks_from_html(target)
        shown = display_blocks_from_html(target)
        matched: set[int] = set()
        for row in fr.rows:
            hits = [i for i, t in enumerate(got) if t == row.key and i not in matched]
            if hits:
                matched.add(hits[0])
            elif row.key:
                issues.append(Issue("err", "G12.missing",
                                    f"封面·{row.id} 清单有、封面上没有：「{row.text[:40]}」"))
        for i, t in enumerate(got):
            if i not in matched:
                raw = shown[i] if i < len(shown) else t
                issues.append(Issue("err", "G12.extra",
                                    f"封面有、清单没有：「{raw[:40]}」——先写进 CONTENT.md 的 `## 封面` 再上封面"))

    # 生成物是否还描述着当前这一版清单
    ep = infer_ep(proj)
    sidecar = proj / "renders" / f"{ep}-cover.json" if ep else None
    if gen is not None and sidecar and sidecar.is_file():
        try:
            want = json.loads(sidecar.read_text(encoding="utf-8")).get("sha256")
        except (OSError, json.JSONDecodeError):
            want = None
        if want and want != sha256(doc.path):
            issues.append(Issue("err", "G12.stale",
                                "封面叠字层是清单改之前生成的（make cover 重跑一次）"))

    # 封面不许说正文里没有的事实
    corpus = norm("".join(r.text for n, f in doc.frames.items() if n != 0 for r in f.rows)
                  + "".join(script_titles(proj).values()) + script_h1(proj))
    for row in fr.rows:
        if row.src.startswith("自有:") or row.role == "标注":
            continue
        tokens = set(IDENT.findall(row.text)) | set(re.findall(r"\d{2,}", row.text))
        for t in sorted(tokens):
            cands = {norm(t)}
            for pre in ("dsh-", "@deepseek-ai/", "@deepseek-ai/dsh-"):
                if t.lower().startswith(pre):
                    cands.add(norm(t[len(pre):]))
            if not any(c and c in corpus for c in cands):
                issues.append(Issue("err", "G12.fact",
                                    f"封面·{row.id} 出现正文里没有的「{t}」——"
                                    f"要么它来自正文（补进清单），要么这行出处写 `自有:<理由>`"))

    # 封面主标题不许另起主题
    titles = norm("".join(script_titles(proj).values()) + script_h1(proj))
    for row in fr.rows:
        if row.role != "标题":
            continue
        if row.key and row.key not in titles and row.key not in corpus:
            issues.append(Issue("err", "G12.title",
                                f"封面·{row.id}「{row.text}」在 SCRIPT 标题和正文标题里都找不到——"
                                f"封面标题不能另起一个主题"))
    return issues


def _near(key: str, pool: list[str]) -> str:
    """给一条误差的最近候选，省掉人肉比对。"""
    import difflib
    hit = difflib.get_close_matches(key, pool, n=1, cutoff=0.6)
    return hit[0][:40] if hit else ""


# ── 确认（lock） ────────────────────────────────────────

LOCK = "content-lock.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_lock(proj: Path) -> dict | None:
    f = proj / LOCK
    if not f.is_file():
        return None
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"_broken": True}


def lock_state(proj: Path, md: Path) -> tuple[str, dict | None]:
    """none（没确认过）/ ok（确认的就是当前这一版）/ stale（确认之后改过）。"""
    lock = read_lock(proj)
    if lock is None:
        return "none", None
    if lock.get("_broken") or not lock.get("sha256"):
        return "stale", lock
    return ("ok" if lock["sha256"] == sha256(md) else "stale"), lock


# ── 报告 ────────────────────────────────────────────────

def report(doc: Doc, proj: Path | None = None) -> tuple[list[Issue], str]:
    proj = proj or doc.path.parent
    issues = check(doc, proj)
    facts = [r for r in doc.rows if r.src not in SRC_PLAIN and not r.src.startswith("?")]
    lines = [f"帧 {len(doc.frames)} · 屏上文字 {len(doc.rows)} 块 · 带出处的事实 {len(facts)} 条"]
    for n, fr in sorted(doc.frames.items()):
        n_fact = sum(1 for r in fr.rows if r.src not in SRC_PLAIN)
        lines.append(f"  F{n} {fr.title}  {len(fr.rows)} 块（事实 {n_fact}）")
    errs = [i for i in issues if i.level == "err"]
    warns = [i for i in issues if i.level == "warn"]
    if errs:
        lines += ["", f"✗ {len(errs)} 条不一致"] + [str(i) for i in errs]
    if warns:
        lines += ["", f"⚠ {len(warns)} 条仅提示"] + [str(i) for i in warns]
    if not errs:
        tail = "，出处均可回链" if not warns else f"（{len(warns)} 条提示未阻断）"
        lines += ["", f"✓ 屏上内容与清单一致{tail}"]
    return issues, "\n".join(lines)
