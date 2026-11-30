# HyperFrames Composition Project

This folder is a [HyperFrames](https://hyperframes.heygen.com) video: HTML, CSS and seekable
animations (GSAP by default) that the `hyperframes` CLI previews in the browser and renders to
MP4.

## Skills — read these first

**Invoke the relevant skill before writing or modifying compositions.** Skills encode framework-specific patterns (e.g., `window.__timelines` registration, `data-*` attribute semantics, shader-compatible CSS rules) that generic web docs don't cover, so compositions written without them break.

**Doing anything with HyperFrames?** Start at `/hyperframes`. Make any video by asking for it; the `/hyperframes` skill carries the contract and the references (each kind of film, story, motion, look, sound, review, captions, overlays). Read it first, especially when there's no project context to orient you.

- `/hyperframes` — read first for any request to make, edit, animate or render a video, motion graphic, captions or overlays. Holds the render contract and the work loop.
- `/hyperframes-cli` — the CLI by job: scaffold, check, look at frames, edit the timeline, preview, render, publish, project history.
- `/hyperframes-registry` — ready-made blocks and components installed as editable source. Search it before hand-building any named visual.
- `/media-use` — get or make any media (music, sound effects, images, voiceover, avatar and generated video, transcripts, cutouts, colour grades) and mix placed audio.
- `/reverse-any-video` — rebuild any video file as an editable HyperFrames project and check it against the original frame by frame (HyperFrames Pro).
- `/style-sampling` — make a new episode on your topic in one of five proven styles (HyperFrames Pro).
- `/figma` — bring a Figma design, frame, logo or brand into a video.
- `/slideshow` — a presentation or pitch deck. Output is a navigable deck, not a rendered MP4.
- `/remotion-to-hyperframes` — bring existing video code or footage into HyperFrames (Remotion first; also Motion Canvas, Lottie, Three.js, canvas, or renders from other tools) and verify it frame by frame against the original.

**Changing how real footage or images look or reveal?** Load `/media-use` and read its `references/media-treatments.md` before editing, even when the request only says dark, flat, boring, retro, private, or “make the reveal cooler.” It governs how footage is treated, never whether media may be used. Use canonical media treatments and seek-safe motion; do not improvise equivalent CSS/SVG filters or overlays.

> **Tailwind v4 projects** (`hyperframes init --tailwind`): see `hyperframes-cli/references/init-and-scaffold.md` (Tailwind).

> **Using a HyperFrames plugin?** Load skills from that installed bundle and follow
> its `hyperframes/references/plugin-installation.md` execution rules. The person updates
> the plugin through its plugin manager; the standalone commands below do not apply.
>
> **Standalone skill missing or stale?** Installing and updating skills is the person's step:
> tell them which skill is missing or stale, and do not run the install yourself. For the user:
> `npx hyperframes skills update <name>` installs/refreshes that skill, and bare
> `npx hyperframes skills update` refreshes the core set plus everything already installed —
> neither pulls the full set. Newly installed skills load in a new agent session.

## Commands

```bash
npm run dev          # human-operated foreground preview (blocks until stopped)
npx hyperframes preview --background  # agent-safe persistent Studio preview
npx hyperframes preview --status      # verify the persistent preview is listening
npx hyperframes preview --stop        # stop it when review is finished
npm run check        # lint + runtime + layout + motion + contrast (one command)
npx hyperframes snapshot --at 1,3,5  # PNG frames at those seconds, to look at before rendering
npm run render       # render to MP4
npm run publish      # publish and get a shareable link
npx hyperframes lint --verbose  # include info-level findings
npx hyperframes lint --json     # machine-readable output for CI
npx hyperframes docs <topic> # reference docs in terminal
```

> **Agents must use `npx hyperframes preview --background` for Studio handoff.** Do not rely
> on a shell/tool `run_in_background` wrapper around `npm run dev`: that foreground process
> remains owned by the invoking session and can disappear while the browser stays open,
> leaving refreshes at `ERR_CONNECTION_TIMED_OUT`. Verify with `preview --status`. The desktop
> app can't edit the project while this preview runs, so `npx hyperframes open` stops it first.
> If you hand the project to the app another way, run `preview --stop` before you do. Otherwise keep it
> alive through review, and stop it explicitly with `preview --stop` afterward.

> **Back from the desktop app.** Once this project was opened in the HyperFrames desktop app, run `npx hyperframes catch-up` before your next change here: it lists what the person asked Framey in the app and which files changed since.

> **Pinned CLI version.** These scripts pin an exact `hyperframes@X.Y.Z` so this project re-renders identically over time. Weeks later that pin lags fixes shipped since. To move up: `npx hyperframes@latest upgrade --project . --check` (shows the delta), then `npx hyperframes@latest upgrade --project .` to rewrite the pins. Always unpinned — the pinned script re-runs the old version against itself.

## Documentation

**For quick reference**, use the local CLI docs command (no network required):

```bash
npx hyperframes docs <topic>
```

Topics: `data-attributes`, `gsap`, `compositions`, `rendering`, `examples`, `troubleshooting`

**For full documentation**, discover pages via the machine-readable index — do NOT guess URLs:

```
https://hyperframes.heygen.com/llms.txt
```

## Project Structure

- `index.html` — main composition (root timeline)
- `compositions/` — sub-compositions referenced via `data-composition-src`
- `meta.json` — project metadata (id, name)
- `transcript.json` — whisper word-level transcript (if generated)

## Linting — ALWAYS RUN AFTER CHANGES

After creating or editing any `.html` composition, **always** run the full check before considering the task complete:

```bash
npm run check
```

Fix all errors before presenting the result. Warnings should be reviewed before rendering.

Then look at what you changed: `npx hyperframes snapshot --at <seconds>` (or `--range START,END`, `--composition <id>`) at the moments you edited, and read the frames before you reply. A passing check does not show how it looks.

## Key Rules

1. Every timed element needs `data-start` and a duration. `data-start` is what marks it as timed; `data-track-index` is an optional Studio display lane the render never reads
2. Give timed visual elements `class="clip"`. The framework keys visibility off `data-start`, not the class, but the shared `.clip` CSS is what gives a scene its full-frame box, and `lint` warns without it
3. Register one paused root timeline per composition on `window.__timelines`:
   ```js
   window.__timelines = window.__timelines || {};
   window.__timelines["composition-id"] = gsap.timeline({ paused: true });
   ```
   Scene timelines manually added to this root must not be paused. A paused
   child does not advance when the root is seeked. The runtime activates
   registered composition siblings, not arbitrary nested scene timelines.
4. A video with sound keeps it on the `<video>` (`data-has-audio="true"`, no `muted`). Use a separate `<audio>` for music, voiceover, replacement audio, J/L cuts, or audio detached in Studio. Silent footage and b-roll: `muted`.
5. Sub-compositions use `data-composition-src="compositions/file.html"` to reference other HTML files
6. Only deterministic logic — no `Date.now()`, no `Math.random()`, no network fetches

## 这一集

本目录是 `__EP__《__TITLE__》` 这一集的**全部内容**。共享脚本在仓库根 `tools/`；
工作区规则见仓库根 `AGENTS.md`；同系列的工程约定与已知坑见 `../dsh-anatomy/AGENTS.md`。
命令一律 `make ...`，全量列表见 `make help`。

### 源 / 生成 / 交付

| 层 | 文件 | 能否手改 |
|---|---|---|
| **源** | `CONTENT.md`、`SCRIPT.md`、`frame.md`、`STORYBOARD.md`、`BRIEF.md`、`FACTS.md`、`compositions/frames/*.html`、`voice/读法规则.md` | ✅ 只改这里 |
| **生成** | `generated/voice_takes.json`、`generated/audio_meta.json`、`generated/caption_groups.json`、`index.html`、`compositions/captions.html` | ❌ 改了必出错 |
| **交付** | `renders/`、`renders/__EP__-review/`（验收包）、`publish/` | ❌ 只读 |

能由脚本重建的，就不许手改；改源头后重跑 `make captions verify`。
G6 会在 `make chain` 里校验：手改或漏跑都会红。G7 校验这些生成物在 `generated/` 下
（`index.html` 与 `compositions/captions.html` 因 HyperFrames 契约必须留原位）。

### 脚本定稿是人工节点（§7.3）——配音前人签

### 写完之后先过费曼审阅，再送人签

`SCRIPT.md` 定稿后的第一件事不是送签，是**让没写过代码的人听一遍**：

```bash
make readability-stub   # 生成 READABILITY.md 骨架（带当前 SCRIPT 指纹与四道必答题）
make readability        # 打印要发给子智能体的整段指令，整段贴给 subagent
                        #   让它加载 /feynman-perspective 技能审阅，产出覆写 READABILITY.md
make readability-check  # 判据：文件在不在、审的是不是这一版、四道必答题答没答
```

`make script-approve` **前置 readability-check**：没审过、或审的是旧版 SCRIPT，人签直接被拒。
改一句旁白，审阅指纹就对不上——必须重审。这不是形式：判据只有一条，
**讲不明白就是没搞明白**；而「读者卡在哪」这件事，写稿的人自己看不出来。

`make narrate` 前置 `script-gate`：`SCRIPT.md` 没被 `make script-approve` 签过、
或签过之后又改了稿，配音一律拒绝。这不是仪式——旁白是人审校链路上**最便宜的拦截点**
（改稿只重配改的句子），烧完 GPU 才发现稿子不对才是最贵的。
agent 起草完 SCRIPT.md 应该停在「请人过目」，而不是自己往下跑；`-y` 代签必须在
note 里写明是人授意，且人实际读过。

渲染完、发布前跑 **`make review`**（约 40s）：生成 `renders/__EP__-review/`，
入口是 `REVIEW.md`——画面（每帧 + 每个切点 + 360px 宽）、时长账（含成片实测偏差）、
字幕语速、音轨波形、♪ 复听清单。这是**给人判**的目录，机器判不了的才是它存在的理由。
改了文案或重渲成片之后，`make review-check` 会告诉你这个包已过期。

### 屏上内容先确认，再动 HTML（G9–G11）

`CONTENT.md` 逐帧列出**这一屏上会出现的每一块字**，每块带出处。它是 HTML 的上游：

```bash
make content         # 清单 ↔ HTML 双向对账 + 出处回链（G9–G11，秒级）
make stills          # 每帧静帧（只截图不编码，十几秒）——先看清这一屏
make content-approve # 确认这一版（写 content-lock.json）；之后再改一个字，确认即作废
```

顺序：写 `CONTENT.md` → `make content` → `make stills` 看图 → `make content-approve` → 写 HTML。

- **G10**：HTML 里出现清单外的字 → 红；清单里有、屏上没有 → 红。所以 HTML 的每个字都必须
  先在清单上被确认过——这一条替代了"记得改完 HTML 同步清单"这种靠不住的口头约定。
- **G11**：`素材`类出处必须能回链——`采集:` 的数字要在回执文件里找得到，`文件:行` 的屏上代码
  必须与仓库原文一致（第 N 行以屏上文字开头）。
- **G9**：确认后改清单 → 那次确认作废，必须重新 `make content-approve`。

封面也在同一份清单里（`## 封面` 节）：系列名、期号、kicker、主标题、副标、右列小字、页脚。
封面的额外判据是 **G12**——封面上出现的每个 ASCII 标识符和多位数字，都必须在正文里出现过；封面特有的说法（英文母题之类）要把该行出处写成 `自有:<理由>`，这等于在清单上明说「这是封面自己编的」。封面主标题必须能在 SCRIPT 标题或正文标题里找到，不能另起一个主题。

封面不用手抄：`publish/cover-overlay.html` 里只有槽位（`{{c-01}}` … `{{c-12}}`），
`make cover` 把清单填进去生成 `renders/<ep>-cover.html` 并截图成 `renders/<ep>-cover.png`。
版式缺槽/多槽时脚本拒绝生成——「字没地方放」和「字没写进清单」是两种不同的错。

新集不要用 `tools/content_bootstrap.py`（它是给老集反向抽清单的）；新集先写清单。
内容错得越晚发现代价越大：改清单是一行字，改 HTML 是重排版式 + 重设锚点，
配完音还要重配、重算时间轴、重分字幕。

**块粒度三定律（EP09 用 5 轮返工换来的）**——G10 对账的单位是 HTML **块**，写画面前先按块想：

1. `div` / `p` / `h1–h4` 结束即一块；**span 不切块**——要分开动画又不分开对账的元素用 span。
2. 一个 div 里的所有文字（含嵌套 span/b/em）合成**一块**——它必须与清单某一行逐字相等；
   引导小字、图例编号要么先进清单，要么 `data-layout-ignore`。
3. `<br>`（非自闭合）**不切块**——想分两块就写两个 div，别指望换行。

### 帧内动效：多目标用 querySelectorAll

`frame-NN.html` 里的 `q()` 是 `querySelector`，**只返回一个元素**。一组元素一起动
（stagger、整组淡入）必须用 `querySelectorAll`；写成 `q()` 不会报错，只会静默地
只动第一个——而 CSS 里已置 `opacity:0` 的其余元素就永远不出现。

`fromTo` 的初始态也一律写进 CSS，不要依赖 stagger 的 immediateRender：否则第一个目标
进了动画、其余保持出厂态，画面会在帧开头「提前亮」。这两个症状 hyperframes check 都不报，
只有在验收包的**开头连拍**里看得见。

### 帧内时间码注释（G8）

`frame-NN.html` 里写 `// 12.80 某句旁白` 当锚点是可以的，但**它不是生成物、没人替你更新**：
改一句文案会让这帧所有句子平移，注释和 tween 还指着旧时点，画面与声音就错位，
而 G1–G7 一条都不会红。`make chain` 的 G8 会拿注释文字去对旁白：文字逐字相同才算锚点，
对不上 0.06s 就红；`tools/frame_anchors.py --fix` 只改注释里的数字。
已发布的集不准动（见 `../dsh-anatomy/frame-anchors-allowlist.json` 的记账方式）。

### `dead_stretch` 怎么判（每集必修）

`hyperframes check` 的 craft pass 会报"画面多久没变化"。看到它先分两种：

- **每帧都报、区间正好是整帧**（`0.00–30.10`、`30.54–68.17`…）→ 分析器没加载到子组合
  时间线，是工具偶发。`make check` 已自动复跑一次；仍复现就跑 `make check-full`，别去改画面。
- **只有单帧报** → 真静置。要么加动效让画面有事发生，要么给"静止是故意的"元素加 `data-hold`
  并在 `STORYBOARD.md` 写明理由。发布前必须处理完，别留到上线后。
