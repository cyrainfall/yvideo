# STORYBOARD — ep13《不会撒谎的日志》

每帧：画面在讲什么 · 屏幕上出现什么 · 事实出处。屏上文字以 `CONTENT.md` 为准，这里只记版式与揭示顺序。
帧内时间码注释写的是**帧内本地时间**（与 `generated/voice_takes.json` 的句子起点一致），G8 会核；
初稿时点为设计值，`make captions` 后按实测校准。

## 视觉总纲

- Substrate：墨底、暖白、1px 发丝线；每帧只有一个蓝焦点（DeepSeek 蓝 `#4D6BFE`）。
- 本集主图形：**一条只往下长的日志**。竖排的事件刻度从帧顶往下排，排到出画——暗示它还在长。
  「已经落盘」的字用暖纸白（`--paper`），「还在缓冲」的用弱灰并加虚线，唯一的蓝只给「正在发生的这一条」。
- 帧类型：F1 日志带、F2 双轨承诺、**F3 砍字节实验**、F4 断口与补记、F5 代际层叠、
  F6 真源与链、F7 迁移流水线、F8 失败分岔、F9 水位与续传。
- 动效只做揭示：说到哪个词才放出哪个元素；进度发丝线覆盖整帧。等宽数字用 JetBrains Mono。
- 数字纪律：这一集正在被录，日志的帧数/行数一直在涨——所以屏上**不放**这些数，只放
  代码里的常量（4、200、7）与本机收据里稳定的结构（`version: 4`、「末尾 7 字节」「1 段解不开」）。

### F1 一条日志

- 画面：左侧一列等宽文本是文件头（`session.v4.jsonl.zstd` 与一行头字段）；右侧一条竖带，
  从帧顶开始往下排密集的小横刻度，每条间隔不等；最底端一条蓝刻度，标注「现在」。
  刻度带在帧底出画，不做收口——它还在长。标题「一条日志」压在左上。
- 揭示：0.00 标题与文件名；~2 头字段；~4.5 刻度从顶部开始往下排；~7 蓝刻度出现；~9 判据句。
- 出处：`session.v4.jsonl.zstd`（本机收据 `capture.txt` 的 file 行）；头字段 `version: 4`
  （`capture.txt` 的 header 行）；「只往后加」= `packages/session/session-persistence/src/index.ts:143`。

### F2 两级承诺

- 画面：两条横轨。上轨 `append`：事件方块进一个短窗口（窗口宽 200 ms，画成刻度尺上的一小段），
  方块在窗口里是虚线边、弱灰——「已接受，不一定落盘」。下轨 `flush`：一条粗的横线闸门，
  方块穿过它变成纸白实心，落到右侧的「盘」方块里。右端竖着三条短刻度，标注三个刷盘点。
- 揭示：0.00 标题；~2 上轨与虚线方块；~4.5 窗口刻度与 200 ms；~7 下轨闸门；~9 方块穿过变纸白；
  ~12 三条刷盘点刻度；~15 判据句。
- 出处：`handle.ts:86-97`（append 契约）、`:99-109`（flush）、`storage.ts:37`（200）、
  `session-checkpoint-policy/src/index.ts:58-82`（三个刷盘点）。

### F3 砍掉七个字节 ★本集的核心演示

- 画面：**照着实验做**。左侧是一叠横条，代表日志的段（zstd 帧），一叠摞到底；右侧是「读到的事件」计数。
  一条竖线从右往左推，把末尾 7 个字节划掉，最下面那一段变成锯齿缺口并整段淡出；
  右侧计数**停住不动**——只掉了那一段里的几条，前面一条没少。随后缺口处盖一个纸白方片「丢弃」。
  底部一条发丝线：「能读到哪，算得出来」。
- 揭示：0.00 标题与那叠段；~2 砍刀的竖线推入；~4 末尾 7 字节被划掉；~6 最后一段锯齿化并淡出；
  ~8 计数停住；~10 「前面的一条没少」；~12 「丢弃」方片；~14 判据句。
- 出处：本机 `capture.txt` 的 `--cut 7` 段（`1 failed to decode`）；语义 =
  `packages/session/session-persistence/src/index.ts:143-148`（撕裂的尾巴永不返回给读方）。
- **这一帧必须看起来像在操作**：手在砍、数字在停。不要做成静态示意图。

### F4 有开始，没有结束

- 画面：一条竖直时间线，从 `turn/start` 起排一串事件刻度，排到某处**断开**——断口画成锯齿短线，
  没有 `turn/end`。断口下方空一段，然后一组纸白色的补记块接上：错误结果、`step/end`、
  `turn/end { interrupted }`，用一条细括号标「追加，不是改写」。左侧留一条细虚线标「原文未动」。
- 与 F3 的区别要在画面上看得出来：F3 是**段被砍断**（物理），这里是**段都在、但少了一个收尾**（逻辑）。
  断口下方刻意留白，不画锯齿。
- 揭示：0.00 标题；~2 开始刻度；~4 事件串；~6 断口；~8 空段与「逻辑上没有收尾」；
  ~10.5 三个补记块逐个落下；~14 括号与判据；~16 `interrupted` 一行。
- 出处：`repair.ts:66-99,196-213`；`agent-loop/src/index.ts:793-812`；
  `types.ts:228-237`；本机 `capture.txt`（最后一条是 `turn/start`，没有 `turn/end`）。

### F5 文件不动

- 画面：三块横向薄板从上到下叠着，代表格式的几份；每块左端是文件名。最下面一块是当前那一份（纸白），
  上面两块只有描边（已提交、不动）。右侧一个新的空板从右边滑进来，接一条从当前那份出发的箭头——
  迁移只写这一个目标。板与板之间没有箭头（不改旧板）。底部一条发丝线写「只新建，不覆盖」。
- 揭示：0.00 标题；~2 三块板；~4 文件名与点 v；~6 「不改名、不替换、不删除」；~8 新板滑入；
  ~10 只新建线；~12 判据「升级不是改旧文件，是长出一份新的」。
- 出处：`session-format/src/filename.ts:5-32`；设计笔记 `:114,:106`；`generation.ts:830-848`。

### F6 一个真源

- 画面：左侧一个巨大的等宽 `4`（蓝），右侧一条链：`0→1→2→3→4`，每段下方写包名缩略。
  链中抽掉一段时，断口画成发丝线断开 + 一个「缺」字标记，旁边写 `is missing`。链尾接一个小方框写「当前」。
- 揭示：0.00 标题与 `4`；~3 链的四段；~6 每段包名；~9 抽掉一段的示意与 `missing`；~12 判据句。
- 出处：`types.ts:90`；`chain.ts:24-33,60-75`；`catalog/generated.ts:17,26-30`。

### F7 迁移不是复制

- 画面：一条从左到右的流水线三节：`解码` → `转换` → `目标`。解码节后面有一条虚线回指上一段的
  解码器，标「复用」；转换节是实线独立框，标「这一段自己的清单」；一条从上一段转换节直连过来的
  箭头被划掉，标「不复用」。右上角一行小字列出 3→4 改的三件事。
- 揭示：0.00 标题；~2 三节；~4.5 虚线「复用」；~7 划掉的箭头与「不复用」；~10 三件事；
  ~13 判据「没读懂，就不能声称保住」。
- 出处：设计笔记 `:70,:76`；`v3-to-v4/README.md:12,185`。

### F8 不可逆的边界

- 画面：一条写入路径，在中点分岔：上路「替换成功」接一个报错标记；下路「替换失败」接「原样」。
  分岔后汇入一个虚线框，框里写 `unknown-state`，框外一条粗横线把后续读写全部截断。
  右下角再画一条被划掉的路：把 `4` 改成 `3`。
- 揭示：0.00 标题；~2 写入路径；~4 分岔；~6 虚线框与 `unknown-state`；~8 截断线；
  ~10 「停用 · 关闭 · 再打开」；~12 划掉的改小版本号；~14 判据「逆转不了已经改过的数据」。
- 出处：`docs/subsystems/storage.md:104,112`；`storage-domain/src/domain.ts:7,92,145,170`。

### F9 接着上次说

- 画面：一条横向的河（沿用 EP11 的刻度语言，但更短）：左端是日志头，右侧是尾部。
  一条竖直蓝线插在中间，标「水位」；水位左侧的刻度是纸白（已确认），右侧是弱灰（未确认）。
  水位上方一条括号写「交出去的一段：连续」。再往下画一条分叉支流，从零刻度开始，标「fork」。
- 揭示：0.00 标题；~2 河与刻度；~4 蓝线水位；~7 左右两种颜色的刻度；~9 括号「连续」；
  ~11 `afterSeq: -1`；~13 分叉支流；~15 钩子句。
- 出处：`session-log-deepseek/src/types.ts:74-84,97`；`index.ts:50-58,151-183,206-262`；
  本机收据 `capture.txt`（`delivery-accepted` 计数与最后一个 `throughSeq`）。

## 事实核对

屏幕上出现的每个事件名、行号、字段、数字都必须能找到出处（仓库路径 + 行号，或本机真实收据）。

| 画面 | 出处 |
|---|---|
| `session.v4.jsonl.zstd` | 本机 `demo/receipts-s2/E07-log/capture.txt` 的 file 行 |
| `version: 4` | 同上 header 行；`packages/core/session/src/types.ts:90` |
| 末尾 7 字节 / 1 段解不开 | 本机 `capture.txt` 的 `--cut 7` 段 |
| 撕裂的尾巴不交出去 | `packages/session/session-persistence/src/index.ts:143-148` |
| `append` / `flush` | `packages/session/session-persistence/src/handle.ts:86-109` |
| 200 ms | `packages/session/session-persistence-jsonl/src/storage.ts:37` |
| 三个刷盘点 | `packages/session/session-checkpoint-policy/src/index.ts:58-82` |
| `turn/start` / `turn/end` | 本机 `capture.txt`；`packages/core/session/src/repair.ts:66-98` |
| `interrupted` | `packages/core/session/src/types.ts:228-237` |
| 补记顺序 | `packages/core/session/src/repair.ts:88-99`；`agent-loop/src/index.ts:793-812` |
| `session.jsonl` / 点 v | `packages/session/session-format/src/filename.ts:5-32` |
| 不改名不替换不删除 / 永不回滚 | 设计笔记 `:114`、`:106` |
| 只新建不覆盖 | `packages/session/session-persistence-jsonl/src/generation.ts:830-848` |
| `SESSION_FORMAT_VERSION = 4` | `packages/core/session/src/types.ts:90` |
| 相邻链、缺一段报错 | `packages/session/session-format/src/chain.ts:24-33,60-75` |
| 3→4 不复用准入清单 | `packages/session/session-format-v3-to-v4/README.md:185` |
| `unknown-state` | `packages/storage/storage/src/error.ts:14`；`docs/subsystems/storage.md:104` |
| 改小版本号不是回滚 | `docs/subsystems/storage.md:112` |
| `afterSeq: -1` | `packages/session/session-log-deepseek/src/types.ts:74-84` |
| 水位三个条件 | `packages/session/session-log-deepseek/src/index.ts:151-183` |
| fork 从零 | `packages/session/session-log-deepseek/src/types.ts:97`；`index.ts:180` |
