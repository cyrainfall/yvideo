# E08 · Remote 调用收据

本集的现场演示：**对一台正在运行的 DSH Host 发真实 Remote 调用**，把「两个程序隔空握手」
这件事变成屏幕上能指认的响应行。

收据只记结构——端点名、HTTP 状态、`result.ok`、`error.code`、`details` 的键名、数组长度。
**不记任何会话标题、消息正文、文件内容**：这些文件要入库，正文不进库。

## 文件

| 文件 | 是什么 |
|---|---|
| `probe_remote.mjs` | 探针本体（Node，无依赖）。只发请求、压结构、打印 |
| `capture.sh` | 自动从 `restart-dsh-macos.sh --status` 抠 token 后跑探针 |
| `capture.txt` | 本次实跑输出（表 F、表 G 里那些行就是它） |
| `sources.sh` | 把 FACTS.md 每条「复核方式」收成一条命令；`census` 段重算所有上屏数字 |
| `sources.txt` | `sources.sh` 的输出，供 G11 的 `采集:` 回链查数 |

## 怎么重跑

```bash
# 1. 确认 Host 在跑，并拿到 token
bash ~/repo/deepseek-harness/scripts/restart-dsh-macos.sh --status
#    listen: 100.64.0.2:3080
#    token:  token=…

# 2. 跑收据（会自动抠上面那行的 token）
cd projects/ep14-两个程序的世界/demo/receipts-s2/E08-remote
bash capture.sh > capture.txt

# 3. 重算所有上屏数字（约 15 秒，要跑两趟 tsc）
bash sources.sh census > sources.txt
bash sources.sh lines >> sources.txt
```

换一台 Host、换一个端口：`BASE=http://127.0.0.1:3080 bash capture.sh`。
token 过期：重新取一次。钉死某条会话：`node probe_remote.mjs --token … --session session-…`。

## 看到什么算对

七条。每条都对应屏幕上的一个字：

| # | 发什么 | 该看到 | 它证明了什么 |
|---|---|---|---|
| 0 | `POST /api/session/list`，不带 cookie | **401** `unauthorized` | 握手在进入网关**之前**就被挡：认证是 Connection 的事，不是 Remote 的事 |
| 1 | 同上，带 cookie | **200**，`ok:true`，值里有 `items` | 一元调用就是一次 HTTP 请求换一次结果 |
| 2 | `fileReferences/list`，`agentId` 给真值 | **200** `ok:true`，拿回数组 | Host 方法签名收的是 `Agent` 活对象，线上传的却是 `SessionId`——中间那层 lookup 真的在跑 |
| 2' | 同端点，`agentId` 给全零 UUID | **200** `error.code = session/not-found` | lookup 解析失败**不是**传输错误：它仍然是业务码，走同一个信封回去 |
| 3 | `session/state` 少给 / 多给 / 给错类型 / 方法名不符 / 信封不合法 | 依次 `gateway/arguments-invalid`、`gateway/arguments-invalid`、`gateway/input-invalid`、`gateway/bad-request`、`gateway/bad-request` | 失败面收敛：五种完全不同的错法，客户端只判一个 `code` |
| 4 | `POST /api/session/nosuch` | **404** 纯文本 `not found` | 不是 Remote 的东西**不冒充** Remote：连 RPC 信封都不给 |
| 5 | `GET /api/remote.mux` 带 / 不带 cookie | **101** / **401** | 流走另一个通道（WebSocket），但和一元调用共用同一条 `/api` 前缀与同一套认证 |

## 一个坑

`restart-dsh-macos.sh --status` 打的那行是 `token: token=xxxx`——**`token=` 前缀是行内容的一部分**，
直接抄进 `--token` 会得到一个 401。`probe_remote.mjs` 里已经把这层前缀吃掉了（`replace(/^token=/, '')`），
`capture.sh` 也剥了一次。这不是洁癖：第一次跑就是这样白跑了一轮，401 看起来像「token 过期」，
实际是「token 前面多了六个字符」。
