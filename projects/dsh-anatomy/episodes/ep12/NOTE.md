# EP12 工作区归档 · 状态说明（2026-11-29 21:56 更新）

## 成片

- `projects/ep12-执行世界/renders/ep12.mp4`（系列副本 `renders/ep12-执行世界.mp4`）
- 1920×1080 · 30fps · H.264 + AAC 48k · **3:32.49**（212.5s）· 26.6 MB
- 渲染：2026-11-29 21:19，hyperframes 默认 5 workers，3m04.2s
- 12 帧 / 57 句 / 60 行字幕；时间轴 212.478s，成片实测偏差 +0.022s

## 这一集是什么

EP11 的收尾钩子是「一队 agent 各说各话，流回来的字节长什么样」——本集把镜头往下游挪：
**模型的手伸进文件系统，一条危险命令跑出去，到底发生什么？**

| 帧 | 回答 | 时长 |
|---|---|---|
| 01 一条删除命令 | 模型的命令行工具发出一条删除；文件还在——不是被拦，是没拿到写的权力 | 12.8s |
| 02 只换参数 | `confine()` 只换 argv 不建进程；交回 argv / enforcement / 方言 / 失败规则 | 17.4s |
| 03 模式在词汇里 | 前两种才进沙箱；`danger-full-access` 不在 `ConfinedSandboxMode` 里；`/dev/null` 显式放行 | 18.9s |
| 04 只管文件 | 网络与进程可见性不在词汇里；会话 cwd 即边界；resume/fork 后重新登记 | 21.9s |
| 05 真跑一次 | Seatbelt 实测：exit 1、`Operation not permitted`、文件还在；完全访问 exit 0、文件没了 | 19.6s |
| 06 归因三步 | 运行器没起来（从未运行）→ 跑起来被挡 → 命令自己失败 | 17.2s |
| 07 不是只看退出码 | 先按整行剥提示行，再找致命签名；被挡与没跑分两个字段报 | 15.3s |
| 08 后端方言 | bwrap 说 EROFS、Landlock 说 EACCES、Seatbelt 说 EPERM；不能取并集 | 21.1s |
| 09 完整与部分 | `partial` 是后端报告的事实；要绝对边界的调用方必须拒绝它 | 12.1s |
| 10 边界归谁 | 模型没有移动目录的工具；能改的是 Host 操作，不是一次对话 | 12.6s |
| 11 换一个世界 | SSH 把文件系统/进程/沙箱根整套搬走；断线不重放，未确认就报未确认 | 24.8s |
| 12 收束 | 四种命运：跑了 / 被挡 / 根本没跑 / 没能确认；钩子 → 日志 | 18.9s |

## 现场收据（真跑过）

- `projects/ep12-执行世界/demo/receipts-s2/E06-sandbox/seatbelt-deny.txt`（本机 macOS 26.6.2）
  走 `LocalSandboxProvider.confine()` → `spawnSync`，与 `dsh-bash-sandbox` 同构：
  只读下 `rm -rf victim.txt` 被包成 `sandbox-exec -p '(deny file-write*) …'`，退出码 1，
  stderr `Operation not permitted`，文件仍在；写普通文件被拒、读成功、写 `/dev/null` 成功；
  同一条命令在完全访问（不调 `confine`、直接 spawn）下退出码 0、文件被删。
  再用 DSH 自己的 `matchesSignature()` / `classifyRunnerFailure()` 判这份真实结果：
  `denied=true · runnerFailure=none`——是「跑过但被挡」，不是「没跑」。
- 脚本：`probe/sandbox_probe.mjs`（命令见 `FACTS.md` 第六节，可重跑）

## 校验

- `make verify` 全绿：G1–G8 + G9–G12 + hyperframes check（0 error / 0 warning）
- 验收包：`projects/ep12-执行世界/renders/ep12-review/REVIEW.md`（24 张帧图 + 11 条切点 + 波形 + 字幕账 + 手机宽度）
- 字幕最密 6.0 音节/秒 2 行；必须复听 0 条；多音字提示 2 条（重新 / 一句）
- 封面：`deepseek-whale-girl` 流水线，母题「工具与权限」（tools-permission / vault），
  seed 1814677029、胸像、角色靠右、denoise 0.6；围裙鲸鱼印花用 `stamp` 补；
  六行标识符列从右上移到左上（角色发梢会压到右列），标题/副标/页脚不动
- 发布：`BV1rh1yzfEaQ`（2026-11-29 21:53 投稿 · aid 117700055599451）· 分区 科技/计算机技术 ·
  声明 含AI生成内容 · 标签 10 个 · 回执 `publish/result.json`

## 与策划案 / 知识库的出入

- 收据走的是 `confine()` + spawn，不是完整的 tool 调用（本机没有可切到只读模式的会话）；
  旁白只说「在只读模式里真跑一次」，不冒充一次工具调用。
- bwrap / Landlock / Windows ACL 三种方言只从源码引用，本机没有实拍；旁白明确说
  「换一个后端，就是换一门语言」，不把三种说成同一台机器上测出来的。
- 旁白原稿的 F12 第四种命运原写「参数不合法」，改稿时换成「跑了但没能确认」，
  与 F11 的 SSH 断线语义闭合（取消不回滚已完成的远端效果）。
