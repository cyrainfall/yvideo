# AGENTS.md

yvideo 是**通用的视频与内容生产工作区**。产品是视频、图和文案，不是软件——这里的"代码"
是脚本、文案、分镜与时间轴。

它装的是**多个独立项目**，不是单一产品：目前有「拆开 DSH」系列（已发布 13 条：EP01–EP12 + EP07.1）、ydesk 讲解片，
以及插画、封面这类零散产出。

## 结构

| 路径 | 是什么 |
|---|---|
| `projects/` | **每个项目一目录，自治**。项目规则写在该目录自己的 `AGENTS.md` 里，就近生效 |
| `doc/` | 跨项目的工作区知识：配音规范、本机 TTS 环境事实、坑与债 |
| `tools/` | 脚本。**目前**是「拆开 DSH」那条流水线的工具（细则见该项目 `AGENTS.md`） |
| `templates/` | 脚手架。**目前**是「拆开 DSH」的单集模板 |
| `voice/` | 音色参考样本（`*.wav` 不入库） |
| `out/` | 成片之外的产出：插画、封面、评测 |
| `learn/` | 第三方克隆，**只读**，各有自己的 `.git`，不入库 |
| `.agents/` | 共享技能安装，等价于 `node_modules`，不入库 |

## 项目

| 项目 | 状态 | 入口 |
|---|---|---|
| 「拆开 DSH」系列（B站源码讲解） | 活跃，EP01–EP12 已发布（含 EP07.1） | `projects/dsh-anatomy/AGENTS.md`（系列共用）+ `projects/ep07.1-…/`、`projects/ep08-事件/`、`projects/ep09-生命周期/`、`projects/ep10-五个刻度/`、`projects/ep11-token的河道/`、`projects/ep12-执行世界/`（单集工程） |
| ydesk 讲解片 | 冻结，不再维护 | `projects/dsh-ydesk-explainer/AGENTS.md` |

**新项目**：在 `projects/` 下建目录、写自己的 `AGENTS.md`（放该项目的源/生成/交付分层、
命令、边界）。不要把自己项目的规则塞进根文件或别人的项目里。

## 跨项目规则

| 操作 | 规则 |
|---|---|
| 提交 `*.wav` / `*.mp4` 等媒体 | ❌ 永不 —— 体积大且可从源头重建，`.gitignore` 已挡 |
| 改 `learn/` 里的任何东西 | ❌ 永不 —— 第三方克隆 |
| 提交密钥 / `.env` | ❌ 永不 |
| 手改生成物（时间轴、字幕、渲染中间件） | ❌ 默认永不 —— 由 G6 指纹拦截（内容与指纹不符即红）；三层见项目 `AGENTS.md` |
| 改屏上内容（这一屏上出现哪些字，**含封面**） | ✅ 先改 `CONTENT.md` 再动 frame HTML / 封面叠字层 —— **清单是上游，HTML 只承载版式**。HTML 或封面上出现清单外的字，`make chain` 的 G10/G12 会红；确认过的清单改一个字，G9 立刻作废那次确认。封面还有一条额外的：它不许说出正片里没有的标识符/数字（G12.fact）。封面叠字层由 `make cover` 从这份清单渲染——版式里只放槽位，不放文案 |
| 旁白稿写完之后 | ✅ 先做**费曼审阅**再送人签：`make readability-stub` → 子智能体加载 `/feynman-perspective` 写 `READABILITY.md` → `make readability-check`。`make script-approve` 前置这道闸，没审过签不了。判据是**讲不明白就是没搞明白**——「外行卡在哪」写稿的人自己看不出来 |
| 确认「这一屏长什么样」 | ✅ `make stills` 出每帧静帧（只截图不编码，十几秒）——**在配音和渲染之前**看，别等成片 |
| 加闸门 | ✅ 必须同时写一组红绿回归（`tools/selftest.py` 加用例）；没有回归的闸门等于没加——它被削弱时不会自己报警 |
| 每次纠正 agent | ✅ 先记 `doc/corrections.md` 一行并填「固化形态」（能机械判的必须落成检查）；`make check-ledger` 保证不空、不留待办 |
| 文档与代码冲突 | ✅ **以代码为准**（2026-11-28 定），改文档不改代码；`make check-docs` 会核对文档里抄的常量 |
| 清理磁盘 | ✅ 先 `make gc` 看报告（每类都写着"删了怎么长回来、要多久"），再 `make gc APPLY=safe`；expensive 类不删 |
| 发布 | ✅ 走对应平台的 skill（B站 / 抖音 / 小红书），回执留在项目目录；README 的「已交付」表由 `make readonly` 对账（`tools/delivery_table.py`） |

## 去哪看

- 工作区地图与结构债：`doc/MAP.md`
- 配音怎么调、语气怎么定：`doc/配音指导.md`
- 本机 TTS 环境事实：`doc/本机TTS-Qwen3.md`
- 已固化的坑与仍欠的债：`doc/corrections.md`
