# EP07.1 名字的三副面孔 — 封面 QA（v2）

生产线：**/deepseek-whale-girl**（鲸鱼娘底图 + frame.md 同源叠字）。v1 出图 2026-11-28 23:5x，
**v2 重做 2026-11-29 01:1x**。ComfyUI `http://100.64.0.8:8188`，`whalegen.py check` 全绿。

## 0. v2 为什么重做

v1 交上去后收到的第一句反馈是「人物形象一点没变」。核查结论：

- 两张底图**不是同一个文件**（sha256 `5d317de7…` vs `9e063bda…`，seed 也不同）；
- 但 v1 的 `cover-plan.json` 里 `props_kind = "exploded"`，而 `whalegen.py` 的
  `draw_prop_shapes` 只认 `panels / gauge / nodes / code / conveyor / swatch / vault` 七种骨架。
  **`exploded` 不是合法值，函数静默走完 if/elif 链，一笔没画。**
- 该函数的注释写得很清楚：init 若只是一片模糊背景，模型没东西可「完成」，
  提示词里的悬浮面板 / 拆解件就会被忽略成纯色背景。
- 于是 v1 的 init 左侧**完全空白**，模型只剩被 IP-Adapter 锁定的角色可画 →
  两期封面在 640px 缩略图下就是同一张。

v1 的 QA 把这件事写成了「模型把场景词吃掉了……标题层承担全部信息」，等于把**生成失败**
包装成**设计取舍**。v2 把它改回来。

## 1. 方案（v2）

| 项 | 值 |
| --- | --- |
| 方案来源 | 手工覆盖（`cover_plan.py` 自动命中的母题是 `ui-render`，被 `frame.md` 的 CSS/字体词带偏） |
| 母题 | **`anatomy` 拆解与解剖** |
| **道具骨架** | **`--props conveyor`**（三条横轨 + 小方块 → 被模型画成三条发光轨道，正好对应三个阶段） |
| 场景词 | three horizontal luminous rails on her left, small glowing modules moving along the rails, one module splitting into three separated parts, exploded view of a single component, dark studio background, volumetric light beams, floating particles, cinematic, high contrast, sharp focus |
| 角色占比 / denoise | `char_ratio 0.50`（半身偏上，手在画外/边缘）/ `0.62` |
| seed | **733908** |
| 侧 | right（标题区压暗在左） |
| 叠字色 | accent `#4D6BFE` / text `#EDEAE3` / muted `#9BA2AD` / faint `#7A8290` |

产出：`covers/ep071-base-v2.png` 1920×1080（1216×684 生成 → 上采样），**底图无任何文字**。

选它而不是 `--props nodes` 或 `panels`：`panels` 是 EP07 用过的四张卡片（会撞）；
`nodes` 出来的是一束尖刺状连线（语义弱）；`conveyor` 的横轨最贴「三个阶段」。

## 2. 必查项

| # | 项目 | 结果 | 说明 |
| --- | --- | --- | --- |
| 1 | 鳍耳（深蓝鳍体 + 白内缘） | **条件通过** | 鳍状、青蓝鳍体 + 白色褶边内缘，不是全白羽毛；但鳍体偏青，未到深海军蓝。与 EP07 同一处未解 |
| 2 | 发色（发根深蓝、发梢亮青） | **条件通过** | 发梢亮青正确；**发根偏浅灰蓝**，比 EP07 淡一档 |
| 3 | 领口（白立领 + 深蓝领结 + 金边蓝宝石） | 通过 | 三项齐全 |
| 4 | 白围裙蓝鲸印花 | 通过 | 右下围裙可见 |
| 5 | 裙摆金线刺绣 | 条件通过 | 半身裁到裙腰，裙摆出画；腰带金扣与袖口金边作为金色呼应 |
| 6 | 手 | **条件通过** | 半身 framing，双手落在画面底部两侧，五指可辨但指形偏细长；360px 缩略图下不可见。**这是选半身的代价**，技能文档明确警告过 |
| 7 | 鲸尾 | N/A | 半身不出画 |

## 3. 叠字层（`publish/cover-overlay.html`，v2 版式）

v1 的右列六行等宽小字（compile time / composition time / call time / declare module /
super(ctx,'shell') / ctx.get('shell')）**整块取消**——人物半身之后头部占到 x≈1100–1920、y≈80–500，
右列必压头发。

v2 的排字：

| 层 | 位置 | 内容 |
| --- | --- | --- |
| 左上 | 110 / 88 | 拆开 DSH + `EP.07.1 · 补丁集` |
| 左上副标签 | 110 / 150 | **一个服务名 · 三个阶段**（2026-11-29 改：原「一个名字」太泛，读者不知道是谁的名字；但不写成「插件名字」——插件名是 npm 包名 `dsh-shell`，本集讲的是 `super(ctx,'shell')` 交出的**服务键名**，两者混了会把 F3「一格一个名字」误读成「两个插件不能同名」） |
| **轨标签** | 左端上方 68 / 456·600·745 | `compile` / `composition` / `call`，右对齐到轨道末端之前，避开轨道上的发光件 |
| 主标题 | 102 / 798，126px | 三副面孔 |
| 副标题 | 110 / 930，34px | 位置就是名字，名字有<em>三次存在</em> |
| 页脚 | 110 / bottom 78 | S02 · 补丁集 · EP07 的答疑附片（2:47） |

不再画底部发丝线：底图自带三条横轨，再加线会打架。

渲染（Chrome headless 视口比窗口少约 40px，故用 1120 高再裁到 1080）：

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --hide-scrollbars \
  --window-size=1920,1120 --screenshot=/tmp/ep071-cover.png \
  "file:///Users/cyx/repo/yvideo/projects/ep07.1-名字的三副面孔/publish/cover-overlay.html"
# 裁 (0,0,1920,1080) → publish/cover.png
```

## 4. 产物

| 文件 | 说明 |
| --- | --- |
| `publish/cover.png` | 最终封面 1920×1080 PNG，1.67 MB，sha256 `fbdd7485…` |
| `publish/covers/ep071-base-v2.png` | v2 底图 1920×1080，sha256 `4dcbeb7e…` |
| `publish/covers/ep071-base.jpg` | v1 底图（保留作对照，**不再被 overlay 引用**） |
| `publish/cover-overlay.v1.html` | v1 叠字页备份 |
| `publish/cover-plan.json` | 方案（含 v2 段：根因、参数、seed） |
| `publish/cover-overlay.html` | 现行叠字页（引 `covers/ep071-base-v2.png`） |

缩略图检查：缩到 640×360，「三副面孔」一口读清；副标题整句可读；三条轨与三个英文标签
构成"三段"的视觉暗示；人物与 EP07 明显不同（半身 vs 胸像、三条轨 vs 四张卡片）。

## 5. 未解

- **鳍耳**：本机无 ControlNet，`inpaint --region` 实际只有 `portrait / landscape` 两个预设
  （技能文档里写的 `ears` 参数不存在），要精确修得给 `--box`；~150px 区域无 IP-Adapter 约束时
  会画回精灵耳。与 EP07 同级，两期都记条件通过。
- **发色偏淡**：v2 发根比 EP07 淡一档。没有直接的参数可调（改 prompt 里的发色词会连带改整体色调），
  暂记条件通过。
- **手**：半身的结构性代价。`inpaint --region hands` 可试，但两只手都在画面下缘、各在一角，
  一次只能修一只；本版判断「缩略图不可见 + 指形尚可」不修。
