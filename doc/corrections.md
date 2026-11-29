# 纠正账本

> 这张表是整个工作区唯一会"自我进化"的地方。
> 机制来自《把 slop 炼成黄金》：**每次纠正 agent，先问能不能变成一次确定性检查；不能，才允许写进散文。**

## 怎么用

每踩一次坑，当场记一行。每集收尾扫一遍：**「固化形态」还空着的，就是下一个闸门。**

这条规则现在有闸门了——`make check-ledger`（`tools/corrections_ledger.py`）：

| 它判 | 它判不了 |
|---|---|
| 每行必须有「固化形态」，且标签认得 | **有没有漏记一整条纠正**（只有当时在场的人知道） |
| 不许留 `待办`：要么固化成检查，要么降级成 `文档` 并写清理由 | 一条规则写得对不对（判据本身要有红绿回归，见 `en_check --selftest`） |
| 行里点名的 `tools/*.py` 必须存在（防止"闸门记了、脚本改名了"的假固化） | 散文类（`文档`）写得够不够清楚 |

翻译：它保证**记了就得交代清楚**，不保证**一定会记**。

| 固化形态 | 含义 |
|---|---|
| `G-R*` | 已变成 `tools/en_check.py` 的规则（读法） |
| `G-♪` | 已变成 `tools/polyphone_check.py` 的复听档 |
| `架构` | 已改成结构（依赖图、目录契约），不再需要人记 |
| `待办` | 还没固化——**这是技术债，不是已经解决**；`make check-ledger` 会红 |
| `文档` | 只能写进散文（判断力/审美，无法自动化） |

---

## 账本

| 日期 | 症状 | 根因 | 固化形态 |
|---|---|---|---|
| 2026-11-28 | 旁白里 `ctx` → "cats"、`PENDING` → "pinned in ding ding"、`browserUse` → "berber use" | 读法规则只活在 `voice/读法规则.md` 的表格里，靠人/agent 记性执行 | `G-R2/R3/R4/R5`：`voice/lexicon.json` + `en_check.py` 强制，selftest 兜底 |
| 2026-11-28 | 「接缝」「重写」「重名」读错，但 ASR 完全听不出（只回写规范汉字） | TTS 无拼音门控；声调差异 ASR 不可见 | `G-♪`：polyphone 三档（`!` 阻断 / `·` 提示 / `♪` 复听），`make listen` 直接给时间点 + 试听命令 |
| 2026-11-28 | 改一句文案要"从 1 重跑到 3"，README 反复写「必须」「否则错位」 | 流程顺序靠记性，不在结构里 | `架构`：Makefile 依赖图 `captions → timing → narrate`、`render → verify` |
| 2026-11-28 | 两个工程的 `tools/` 已分叉（`voice_build.py` 两份 DIFF） | 工具没有单一实现，复制即漂移 | `架构`：仓库根 `tools/` 单一实现（ROOT 跟随 cwd），`dsh-anatomy` 已切过来；`dsh-ydesk-explainer` 冻结为旧副本 |
| 2026-11-28 | README 交付表曾停在 EP06，而 EP07 已发布 | 人工回填表格 | `G`：`tools/delivery_table.py` 对账（已发布没列 / bvid 不符 / 成片或归档不见了 → 红），接进 `make readonly`。**不代笔**：标题与括号注释是人的判断，机器只指出缺口 |
| 2026-11-28 | 改稿后漏跑 `timing.py`、或手改 `index.html` 的 `data-duration`，字幕与时间轴静默错位（成片才发现） | 五条不变量只写在 README 散文里，漏跑不报错 | `G1–G5`：`tools/gate_chain.py`，`make chain` 已接进 `make verify` |
| 2026-11-28 | `hyperframes check` 约 5 次红 1 次：报 7 条 `dead_stretch`，时间区间正好覆盖**每一帧的整段**（0.00–30.10、30.54–68.17…），同批 `runtime` 也多出 2 条 | **不是画面真静止**。分析器在该会话里没看到子组合时间线（动画未注册/未加载），于是把每帧判成全程静止；重跑即恢复 | `架构`：`make check` 首次红自动复跑并打印告警；`make check-full`（`--no-cache`）拿准信。**判别特征：全帧均匀报警＝分析失败，单帧静置＝真内容问题** |
| 2026-11-28 | 两个工程的工具已分叉，且「一集一工程」需要共享 tools | 工具锚在工程目录 | `架构`：tools 上移 + 模板化（`templates/episode/` + `make new-episode`） |
| 2026-11-28 | EP07 已发布后仍被 `dead_stretch` 报警，是否要改已上线成片 | 报警本身是分析失败（见上一行） | `文档`：决定 B —— **不动已发布成片**；把判别特征写进模板，EP08 起在 verify 阶段处理真静置 |
| 2026-11-28 | 新脚手架被自己的多音字闸门判红：`polyphone_check` 把帧外的说明文字当旁白扫 | 与 `en_check` 的"只扫帧内叙事行"口径不一致 | `G`：`polyphone_check` 加 `frame == 0` 跳过，两边口径统一 |
| 2026-11-28 | `make verify-all` 输出的中文出现乱码、`$$d` 变量为空 | Makefile 里 `$$变量` 紧跟全角括号时，make 吞掉多字节首字节 | `文档`：写成 `$$d （无`（留空格）；已记入 MAP 已知坑 |
| 2026-11-28 | `caption-overrides.json` 只写不读，且每次 `make captions` 都会把它重置成 `[]`——手填的覆盖会被静默清掉 | 占位实现忘了接消费方 | `架构`：删除该写入与文件；要真做覆盖，先实现读取再开放入口 |
| 2026-11-28 | 「生成物禁止手改」只写在 AGENTS 的一行表格里；G1–G5 查的是一致性，人改完只要自洽就全绿，改错层完全不可见 | 只有约定，没有强制 | `G6`：`tools/gen_manifest.py` 边车指纹（自身内容 / 上游 / 生成器），接进 `make chain`；手改与漏跑分别报错并指名下一步 |
| 2026-11-28 | `make listen` 无端报「voice_takes.json 比 SCRIPT.md 旧」并退出 3，而两个文件内容一个字都没变 | 新鲜度用 **mtime** 判：`git checkout` / `cp` 恢复文件会把时间戳改新；反过来 `cp -p` 保留旧时间戳时，真落后又能蒙过去 | `G`：`en_check.stale()` 与 `gate_chain` G2 改成**内容判据**（逐帧旁白 / (帧号, 路径, 时长) 投影）；「生成器改了没重跑」交给 G6 的 `tool_sha` 提示，时钟不再参与判据 |
| 2026-11-28 | 字幕语速把 `bash-local` 记成 10 个字，于是正常的一行被标成「8.3 字/秒 读不完」 | 度量口径错：按字符数算，拉丁词按字母膨胀 | `架构`：`review_build.py` 改用**音节当量/秒**（汉字 1、一个拉丁词 1），阈值 6；错的是度量不是字幕 |
| 2026-11-28 | 「这一集能不能发」只有 `make verify` 的绿灯，画面/语速/读音仍要人去翻终端和记忆 | 机器能判的都进了闸门，人才能判的没有落点 | `架构`：`make review` → `renders/epNN-review/`（REVIEW.md + 抽帧 + 切点条 + 波形 + 时长账 + 复听表 + checks.txt + manifest 指纹），`make review-check` 判过期，接进 `make verify-all` |
| 2026-11-28 | G6 上线后，两份 Makefile 的 help 与 README 仍写「链路 G1–G5」，`START-EPISODE` 仍写「5 条链路不变量」 | 加闸门时只改了代码和自己的说明，没扫全仓引用 | `文档`：加闸门时必须 `grep` 旧编号；已全仓校正为 G1–G6 |
| 2026-11-28 | 「已交付」表 EP06 写 4:06.3，`renders/` 里那份是 4:09.0；平台回执 247s | 成片在**发布之后**被重渲过（文件 mtime 00:29 晚于发布 00:08），仓库里的渲染物和上线的那一版不再是一回事 | `文档`：表写发布那一版（发布事实），本地文件不改名不覆盖；`delivery_table.py` 把「本地成片与表内时长不同」报为提示而不是错误 |
| 2026-11-28 | 源和生成物平铺在工程根：`voice_takes.json`、`audio_meta.json`、`caption_groups.json` 与 `SCRIPT.md` 并排 | 「禁止手改」只是表格里的一句话；最近的编辑动作永远是改那个长得像数据的文件 | `架构`：生成物移到 `generated/`（`tools/paths.py` 成为布局的唯一答案），G7 检查根上有没有旧残留，`tools/migrate_layout.py` 幂等迁移。`index.html` 与 `compositions/captions.html` 因 HyperFrames 契约必须留原位，那两个仍只由 G6 兜 |
| 2026-11-28 | 新脚手架里 `make captions` 直接 FileNotFoundError：`generated/voice_takes.json` 写不进去 | 布局改了，但"那个目录还不存在"这件事没人管——老工程有目录，新工程没有 | `G`：`paths.py` 在 import 时 `GEN.mkdir(exist_ok=True)`。踩坑方式值得记：**改布局只在已有工程的路径上验证，新工程第一次跑就崩**，是 EP99 脚手架冒烟测试抓到的 |
| 2026-11-28 | `captions_build.check_freshness()` 还在用 mtime 判新旧，和当天早些时候修掉的 `en_check.stale()`、G2 是同一个误报源 | 修误报时只改了看到的两个副本，没 grep 全仓同类判据 | `G`：改成内容投影（帧号 / 路径 / 时长）。教训：**同一个错误在这个仓库里通常有 3 个副本**——修一处必须 grep 全仓 |
| 2026-11-28 | `frame-04/05.html` 里 8 条时间码注释与旁白起点差 0.24–0.69s（注释写 8.50s，那句旁白其实在 7.97s），tween 也跟着旧时点走 | 注释是人的备忘，改文案后整帧平移，没有任何东西会因为它过期而报警；`hyperframes check` 只查布局与动效，G1–G7 只查数据一致性 | `G8`：`tools/frame_anchors.py` 拿注释文字逐字对旁白（44 条可判锚点），偏 0.06s 即红；`--fix` 只改注释数字。已发布的 EP07 不改，8 条记进 `frame-anchors-allowlist.json` 明写理由 |
| 2026-11-28 | `doc/配音指导.md` 说「服务地址与 key 走 `TTS_URL` / `TTS_KEY`」，而 `tools/voice_build.py` 早就是硬编码 `127.0.0.1:8010`、无鉴权、用 `ref_audio` 克隆；`templates/episode` 里还写着 VoiceStudio `d38028e2` | 文档写一个世界、代码跑另一个世界，两边各自自洽，只有新来的人会被骗；这类分歧不会自己消失（挂了至少两轮没人定） | `G`：定规则**文档与代码冲突以代码为准**，按代码事实重写 §3.1/§6.1 与两份模板；`tools/doc_facts.py` 抓出文档里的端点与 `voice_build.ENDPOINT` 对账（`make check-docs`，进 `verify-all`） |
| 2026-11-28 | 纠正账本是整个工作区唯一自我进化的地方，但它自己没人管：可以漏记、可以记了不填「固化形态」、可以填 `待办` 永远不动，而没有任何东西会报警 | 「每次纠正变成一条检查」这个机制，唯一没被检查的就是它自己的产出 | `G`：`tools/corrections_ledger.py`（`make check-ledger`，进 `verify-all`）——每行必须有固化形态、不许 `待办`、点名的 `tools/*.py` 必须存在。它明写判不了「漏记」，只保证「记了就得交代清楚」 |
| 2026-11-28 | EP07.1 开场句写「上一集播完，被问得最多的是同一个问题」——实际只有用户一个人问过 | 旁白天然倾向给自己找一个「观众要求」的理由，听起来更必要；而 G1–G8 查数据一致性、`en_check` 查发音、`polyphone_check` 查多音字，**没有一条读「这句话是不是真的」** | `G`：`tools/claim_check.py`（`make readonly`，带 `--selftest`）扫帧内旁白，两档——社会证明措辞（被问得最多/很多人问/后台收到/应观众要求…）阻断；`评论区`/`弹幕`/`催更` 提示待人工确认。**它只判词表，判不了真相**：其余事实断言仍靠 `FACTS.md` 逐条对账 |
| 2026-11-29 | EP07.1 首帧大字写「位置，到底是什么」——没有主语，静音第一眼读成排版 / 地理 / 职位；而且它与底部字幕是同一句，等于把同一个歧义说了两遍 | 写文案时把「本片要定义的核心词」直接当成了标题，忘了首帧的第一职责是「让人一秒知道这是什么」；系列惯例又是画面大字＝旁白第一句的强化，强化时恰好删掉了唯一的语境 | `文档`：审阅纪律——`make review` 后先拿 `review-beats.jpg` 第一格当缩略图看，别从后面的帧开始（「第一眼懂」判不了，无机械闸门）。文案改为「一个名字，三个位置」，用「名字的」把术语钉回代码语义，同时与字幕同词 |
| 2026-11-29 | EP07.1 封面 v1 与 EP07 肉眼几乎同款：底图左侧空白，只有被锁定的角色，观众第一反应是「复用旧图」 | `cover-plan.json` 写了 `props_kind="exploded"`，而 `whalegen.draw_prop_shapes` 只认 7 种骨架；非法值走完 if/elif 链**一笔不画**、不报错。注释早就写明「init 没有轮廓，提示词里的道具会被忽略成纯色背景」——静默失败正好命中这句话 | `文档`：封面生成纪律——先看 `covers/_init_*.png`（骨架是否真的画上去），再看成图；`props_kind` 合法集合只有 `panels / gauge / nodes / code / conveyor / swatch / vault`。已记在 `publish/cover-qa.md` §0（无机械闸门，静默失败只能靠人看 init 发现） |
| 2026-11-29 | EP09 写帧 HTML 与 CONTENT 对账来回循环约 5 轮：卡片拆成上下两个 div、格子数字外再包 i、`<br>` 想分行、引导小字直接写进 HTML——每一处都让 G10 报 extra/missing，而错误消息只说「清单没有」不说「块怎么切」 | G10 的对账单位是**HTML 块**（div/p/h1-h4 结束即一块），不是视觉元素：span 不切块、`<br>`（非自闭合）不切、一个 div 里的所有文字合成一块。写画面前没按块粒度设计，等于清单和屏上说的是两种语言 | `文档`：块粒度三定律写进 `templates/episode/AGENTS.md`（div 才切块、span 随意摆位、屏上每个 div 先想好它对应清单哪一行）。G10 本身已是闸门，固化的是「写之前先想」的知识 |
| 2026-11-29 | EP09 从写稿一路顺跑到成片，用户问「为什么不等我先审阅」——SERIES-S2-PLAN §7.3 定的人工节点**脚本定稿**被跳过 | START-EPISODE 的顺跑表里没有「人审脚本」这一步，`make narrate` 也就没有任何东西拦「脚本没人签过」；7.3 写的人工节点只活在策划文档里，链路上没有落点 | `G`：`tools/script_lock.py`（`make script-approve` 人签 SCRIPT.md 指纹，改稿即作废）+ `make narrate` 前置 `script-gate`（无签/过期即拦）+ `gate_chain` G0 对未签工程报红；selftest 加红绿用例。老工程无 lock 时 verify 报提示不报错，narrate 一律要签 |
| 2026-11-29 | EP10 帧 8 的四个结局签：CSS 置 opacity:0 后「只出现 committed，其余三个永远不出现」；再往前一版更糟——四签在帧开头就全亮 | 动效写成了 `tl.to(q("#f8-chips .chip"), … stagger)`，而 `q` 是 `querySelector`，**只返回第一个元素**；GSAP 对单个目标不报错，stagger 静默退化成单元素动画。前一个现象则是 `fromTo` + stagger 的 immediateRender 只把第一个目标置为 from 态 | `文档`：写进 `templates/episode/AGENTS.md`——多元素动效必须 `querySelectorAll`（`qa`），`q` 只用于单个元素；`fromTo` 的初始态一律写进 CSS，不要依赖 immediateRender。无机械闸门（hyperframes check 不查），「开头/中点两张连拍」是唯一能看见它的地方 |
| 2026-11-29 | EP10 SCRIPT 有两行各写了两句（`…。…。`），配音照句切分后 G1 报「脚本 6 句 vs take 8 句」 | SCRIPT 的契约是**一行一句**；写稿时按语义合并了两句，而 TTS 与 voice_takes 按句号切分，两边句数天然错位 | `G`：G1 已拦（逐句比对）。本条固化的是写稿动作：SCRIPT 一行一句，两句就两行——不必等 G1 报错 |
| 2026-11-29 | EP10 封面 v1 角色在左、叠字层标题也在左，标题大字直接压在角色身上 | `cover-plan.py` 按母题给了 `side: left`（角色靠左），但 `publish/cover-overlay.html` 的标题槽固定在左下；两处都「有理由」，合起来就是撞车 | `文档`：封面纪律——叠字层标题在哪一侧，底图角色就必须在另一侧；`side` 与版式不匹配时优先镜像底图（`sips -f horizontal`）而不是改版式。已写进本集 `publish/cover-qa.md` 的版面节 |
| 2026-11-29 | EP13 首轮静帧里，F1 的 37 条日志刻度、F3 的 12 个日志段、F9 的 17 条事件刻度**全部不可见**；同一帧里用 `q('#id')` 的单元素 tween 却全部正常。`hyperframes check` 一条都不报（0 error） | 帧内成组装饰元素写成 `qa("#fN .cls") + stagger` 的 `fromTo`，初始态又在 CSS 里 `opacity:0`——tween 没落到这些元素上时，它们就永远保持 0。**不可见不是报错，闸门看不见** | `文档`：帧内成组元素一律**逐元素 tween**（`for` 循环 + `querySelectorAll('.cls')`，class 选择器不带 `#fN` 前缀），或把最终态写进 CSS、只让 GSAP 从 0 淡入。判据「这个元素最终该不该出现」机器分不出，所以只能靠 **`make stills` 逐帧看**——这正是静帧存在的理由，别跳过 |
| 2026-11-29 | EP13 成片里「逻辑上**没收**尾」被 TTS 读成 mòshōu（查封没收）；同批还有「**重开**」「只往后**长**」两处同类风险 | 多音字闸门 `polyphone_check.py` 的 WORDS 词表里**根本没有「没」**——闸门只覆盖了它认识的词，覆盖不到的词等于没有闸门。根因不是漏了一个字，是「按字查」这个模型不对：真正的触发条件是**前后两字拼成另一个更高频的熟词**（没收/重开/往后长），而「没」单独出现（没少/没写/没有结束）一直是对的 | `G-!`：`polyphone_check` 加三条硬词条（没收 / 重开 / 往后长）+ selftest 用例「多音字：没／没收」；`projects/ep13-日志/voice/读法规则.md` 记下判据——查的不是字，是**两字连读会不会撞上别的熟词** |
| 2026-11-29 | EP13 投稿后 `make readonly` 报「EP13 已发布但『已交付』表一行都没解析到」，把 README 里的表当成被删了 | `delivery_table.py` 只认**工程目录**的 `README.md`，而这一系列的表一直在 `projects/dsh-anatomy/README.md`。EP11/EP12 发布后没红，只是因为**没人在这两个工程目录里跑过它**——闸门一直在，判的位置一直不对 | `架构`：交付表只有一个家 —— 工具先找工程 README，没有就回落系列 README，并把表里的相对路径按**表所在目录**解析（`DOCBASE`），不再假设表在 cwd |
