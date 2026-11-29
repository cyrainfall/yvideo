# EP10 封面验收记录

## 0 版面（第一优先）

- 叠字层 `cover-overlay.html` 的标题槽在**左下**，所以底图角色必须在**右侧**。
  `cover_plan.py` 按母题给的是 `side: left`（角色靠左）——两者冲突，标题会直接压在角色身上。
- 处理：生成后把底图水平镜像（`sips -f horizontal`），角色到右侧、左侧留暗区。
  **不要**为了迁就底图去改叠字层版式：版式是系列资产，底图每期都换。
- 左侧再加一层 0.9→0 的横向 scrim（`publish/cover-overlay.html` 的 `.scrim`），
  保证 kicker 与页脚在蓝色背景上仍然可读；kicker/页脚色改用 `#9BA2AD`。

## 1 身份六项（按 skill 的 QA 顺序）

| 项 | 结果 | 说明 |
|---|---|---|
| 鳍耳 | ✓ | 深蓝鳍体 + 白内缘，没有变成白羽毛 |
| 发色 | ✓（可接受） | 发根偏亮的蓝紫、发梢亮青；在系列可接受范围 |
| 领口 | ✓ | 白立领 + 深蓝领结 + 蓝宝石（金边） |
| 围裙蓝鲸印花 | ✓（补） | 生成时丢了，用 `whalegen.py stamp --at 0.335,0.775 --scale 0.075` 贴回 |
| 裙摆金线刺绣 | —（N/A） | 胸像取景，裙摆不在画面里 |
| 手 | —（N/A） | 胸像取景，手出画（本机画手不稳，这是故意的） |

## 2 生成参数

- 母题：`concurrency`（并发与调度），`props_kind: conveyor`，seed `104679099`
- 姿态：`side_glance`，`char_ratio 0.45`，`denoise 0.62`，`side: left`（后镜像）
- 底图：`cover-base.jpg`（1920×1080）；原始生成 `_init_cover-base_raw.jpg` 保留
- 叠字：`make cover` 从 `CONTENT.md` 的 `## 封面` 渲染，`make cover-check` 通过

## 3 系列差异

- 与 EP09（plugins / right）、EP08（events-stream / right）母题、朝向都不同。
- 与 EP07.1（anatomy / right）也不同：本集没用「拆解解剖」母题，改用并发调度的传送带 / 平行光轨。
