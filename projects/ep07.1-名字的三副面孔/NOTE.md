# NOTE — EP07.1《名字的三副面孔》

> 状态：**已发布** 2026-11-29 11:20 · [BV1sh15z7Ee8](https://www.bilibili.com/video/BV1sh15z7Ee8) · 提交时转码中
> 定位：EP07 的**补丁集 / 答疑附片**，不进 EP08–EP18 主线，不单独占交付表新行
> 成片：`renders/ep07.1.mp4` · 验收包：`renders/ep07.1-review/REVIEW.md`

## 成片

| 项 | 值 |
|---|---|
| 时长 | **2:47.42**（时间轴 167.420s / 成片实测 167.433s，偏差 +0.013s） |
| 规格 | 1920×1080 · 30fps · H.264 + AAC 48k stereo |
| 体积 | 8.8 MB |
| 帧 / 句 / 字幕 | 6 帧 / 42 句 / 42 行 |
| 渲染命令 | `plugin-cli.mjs render --quality high --workers 1 --experimental-fast-capture` |

`--workers 1 --experimental-fast-capture` 不是偏好，是本机内存条件下的**唯一通路**：
默认截屏路径在 swap 9GB、free 60MB 时会在运行中途 `CAPTURE_PROTOCOL_TIMEOUT`（EP07 踩过）。
渲染前先看 `vm_stat` 与 `sysctl vm.swapusage`，并清掉遗留的 `chrome-headless-shell`。

## 这一集是什么

EP07 讲了"一个能力、三个位置"，但**没有定义"位置"本身**，也没解释"定义为什么必须是类"。
本片只修这三处认知断层：**位置就是名字，名字在三个阶段有三副面孔**。

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 为什么有这一集 | 位置就是名字 | 22.7s |
| 02 编译期：名字是一个类型成员 | 声明被擦掉、类留下 | 29.0s |
| 03 装配期：名字是一格 | super 占位、第二个抛错 | 26.1s |
| 04 使用期：ctx 是一次询问 | 代理 + 两条路 | 35.2s |
| 05 一个作用域一格 | 修正 EP07 的措辞 | 29.1s |
| 06 三副面孔，一条判据 | inject vs ctx.get | 25.3s |

## 现场收据（都真跑过）

- 擦除证据：`lib/index.js` 里 `interface Context` 出现 **0** 次；`lib/types/index.d.ts:14` 还在
- 探针 `probe/position-probe.ts`：占位抛错 / 未声明即抛 / `ctx.get` 拿到 / 隔离共存，四行原始输出
- 收据存档：`../dsh-anatomy/demo/receipts-s2/E07-1-position/`（`erasure.txt`、`probe-output.txt`、`pron/`）

## 审阅定稿的三处改动

1. **开场不再编"观众要求"**：原稿写「被问得最多的是同一个问题」，实际只有用户一个人问过。
   改为「上一集少说了一句」，标题也从「所以你没看懂」改成「为什么有这一集」。
   → 顺手加了闸门 `tools/claim_check.py`（见 `doc/corrections.md`）。
2. **F1 三格加宽**：`composition time` 原本溢出到第三格。
3. **全局字号 +15%、标题与副标题重新分行**：360px 宽下原本全糊；版式按"手机上还读得清"重排。
4. **首帧大字重写（2026-11-29）**：原「位置，到底是什么」没有主语，静音第一眼会读成排版 / 地理 /
   职位——而且它和底部字幕是同一句，等于把同一个歧义说了两遍。改为「**一个名字，三个位置**」：
   "名字的"把"位置"钉在代码语义里，同时与字幕里的"位置"同词，声画不打架。**只改画面，旁白
   一字未动**（时长、音轨、字幕全部不变），重渲一次；`hyperframes check` 0 error / 0 warning。
5. **封面重做 v2（2026-11-29 01:1x）**：v1 被指出「人物形象一点没变」。根因不是复用旧图，而是
   `props_kind="exploded"` 不是 `whalegen` 的合法骨架值，**静默一笔没画** → init 左侧空白 →
   模型只剩被锁定的角色可画。v2 换 `--props conveyor`（三条横轨＝三个阶段）、`char_ratio` 0.45→0.50
   （半身）、新 seed，并把右列六行英文取消、三个英文标签改贴在线左端。详见 `publish/cover-qa.md`。

## 已知欠账

- 读法：**隔离实测 4 词 + 成片 ASR 复核已做**。`make asr` 报 1 句可疑（F3「shell 包里」被中文模型
  听成"晒包"），用英文模型复核为 "not in the **shell** box" —— 转写限制，不是发音错。
  证据记在 `voice/读法规则.md` 的「成片 ASR 复核」。
- 仍未做的：耳朵复听（`listen.md` 里 1 条「接缝」fèng/féng），机器判不了。
- 发布物已交付：`publish/title.txt`、`desc.txt`、`tags.txt`、`cover.png`；回执在 `publish/result.json`
  （bvid `BV1sh15z7Ee8`、aid 117697555728100、cid 44013389352、tid 231、封面 URL）。
- 验收包的 `listen.md` 有 1 条 ♪ 复听项（「接缝」fèng/féng），未听。

## 规模提醒

原计划 3:05，实测 2:47 —— 比预报短 18 秒，因为句子比预估更密（平均 4.0s/句 vs 预估 4.6s）。
若觉得偏快，可只对 F4（35.2s / 8 句）单独放慢，不必全片重配。
