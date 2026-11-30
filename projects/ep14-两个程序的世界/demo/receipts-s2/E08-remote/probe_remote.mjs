#!/usr/bin/env node
/**
 * 本集的现场收据：对一个**正在运行的 DSH Host** 发真实 Remote 调用，只记录结构不记录内容。
 *
 * 为什么需要它：这一集讲的是「Host 与 Client 隔空握手」。屏幕上的每个码、每个字段名，
 * 都必须是这台机器上真跑出来的，不是从文档抄的。文档会落后于代码（本集就抓到一处），
 * 但一个 200 响应里的 `code` 不会。
 *
 * 用法：
 *   node probe_remote.mjs --base http://100.64.0.2:3080 --token <launch-token>
 *   （token 取自 `bash scripts/restart-dsh-macos.sh --status` 的 token= 行）
 *
 * 只输出：端点名、HTTP 状态、result.ok、error.code、error.details 的键名、值里数组长度。
 * 不输出任何会话标题、消息正文、文件内容——收据留在仓库里，正文不。
 */

import http from 'node:http'
import { URL } from 'node:url'

const argv = process.argv.slice(2)
const arg = (name, fallback) => {
  const i = argv.indexOf(`--${name}`)
  return i === -1 ? fallback : argv[i + 1]
}
const BASE = arg('base', 'http://100.64.0.2:3080')
// --status 打印的是整行 `token: token=…`，抄进来时会带上 `token=` 前缀；这里一并吃掉。
const TOKEN = arg('token', process.env.DSH_TOKEN ?? '').replace(/^token=/, '').trim()

const lines = []
const say = (text = '') => lines.push(text)

/** 一次 HTTP 请求，返回 { status, headers, body(text) }。 */
function request(method, path, { body, headers = {}, cookie } = {}) {
  const url = new URL(path, BASE)
  return new Promise((resolve, reject) => {
    const req = http.request(
      {
        method,
        hostname: url.hostname,
        port: url.port || 80,
        path: url.pathname + url.search,
        headers: {
          ...(cookie === undefined ? {} : { cookie }),
          ...(body === undefined
            ? {}
            : { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) }),
          ...headers,
        },
      },
      (res) => {
        const chunks = []
        res.on('data', (c) => chunks.push(c))
        res.on('end', () =>
          resolve({ status: res.statusCode, headers: res.headers, body: Buffer.concat(chunks).toString('utf8') }),
        )
      },
    )
    req.on('error', reject)
    if (body !== undefined) req.write(body)
    req.end()
  })
}

/** 握手拿 cookie：带 token 的 GET / 返回 303 + Set-Cookie，裸请求 401。 */
async function authenticate() {
  const res = await request('GET', `/?token=${encodeURIComponent(TOKEN)}`)
  const setCookie = res.headers['set-cookie'] ?? []
  const cookie = setCookie.map((c) => c.split(';')[0]).join('; ')
  say(`# 认证：GET /?token=… → ${res.status}${cookie === '' ? '（无 cookie）' : '（拿到 1 张 cookie）'}`)
  return cookie
}

/** 发一次 RPC，把结果压成一行结构描述。 */
async function rpc(cookie, endpoint, args, { method = endpoint, rawBody } = {}) {
  const body = rawBody ?? JSON.stringify({ type: 'client-request', rpcId: `p-${endpoint}`, method, payload: { args } })
  const res = await request('POST', `/api/${endpoint}`, { body, cookie })
  let parsed
  try {
    parsed = JSON.parse(res.body)
  } catch {
    return { status: res.status, kind: 'non-json', note: res.body.slice(0, 40) }
  }
  const result = parsed.result ?? {}
  if (result.ok === true) {
    const value = result.value
    const shape = Array.isArray(value) ? `array(${value.length})` : typeof value
    const keys = value !== null && typeof value === 'object' && !Array.isArray(value)
      ? ` keys=${Object.keys(value).join(',')}`
      : ''
    return { status: res.status, ok: true, shape, keys }
  }
  const error = result.error ?? {}
  return {
    status: res.status,
    ok: false,
    code: error.code ?? '(none)',
    detailsKeys: Object.keys(error.details ?? {}).sort().join(','),
  }
}

const show = (label, r) => {
  if (r.ok === true) say(`${label}\n    → ${r.status} ok  value=${r.shape}${r.keys}`)
  else if (r.ok === false) say(`${label}\n    → ${r.status} error.code=${r.code}  details.keys=${r.detailsKeys}`)
  else say(`${label}\n    → ${r.status} ${r.kind}  ${r.note ?? ''}`)
}

/** 裸 WebSocket 升级，只看到 101 就断开——证明流通道在同一个 /api 上。 */
function upgrade(path, cookie) {
  const url = new URL(path, BASE)
  return new Promise((resolve) => {
    const req = http.request({
      method: 'GET',
      hostname: url.hostname,
      port: url.port || 80,
      path: url.pathname,
      headers: {
        ...(cookie === undefined ? {} : { cookie }),
        connection: 'Upgrade',
        upgrade: 'websocket',
        'sec-websocket-version': '13',
        'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==',
      },
    })
    req.on('upgrade', (res, socket) => {
      resolve({ status: res.statusCode })
      socket.destroy()
      req.destroy()
    })
    req.on('response', (res) => {
      resolve({ status: res.statusCode })
      req.destroy()
    })
    req.on('error', (e) => resolve({ status: `error:${e.code ?? e.message}` }))
    req.setTimeout(4000, () => {
      resolve({ status: 'timeout' })
      req.destroy()
    })
    req.end()
  })
}

const main = async () => {
  say('# Remote 调用收据 — 对运行中的 DSH Host 发真调用，只记结构不记内容')
  say(`# base ${BASE}`)
  say(`# taken ${new Date().toISOString()}`)
  say()

  say('## 0 · 没带 cookie 的裸调用')
  show('  POST /api/session/list（无 cookie）', await rpc('', 'session/list', { _request: { limit: 1 } }))
  say()

  const cookie = await authenticate()
  if (cookie === '') {
    say('！没拿到 cookie，后面的调用会全部 401。token 过期了？重取 --status 的 token= 行。')
    console.log(lines.join('\n'))
    process.exit(1)
  }
  say()

  say('## 1 · 一元调用：真拿回一个值')
  const list = await rpc(cookie, 'session/list', { _request: { limit: 1 } })
  show('  session/list', list)
  // 只取 identity 用，不打印标题。可以用 --session 钉死，否则取列表第一条——
  // 换一条会话，第 2 节那个数组长度就会变（取决于该会话的工作目录），所以收据里
  // 记的是「本次这条会话的实测值」，不是一个可背诵的常数。
  const pinned = arg('session', '')
  const body = await request('POST', '/api/session/list', {
    body: JSON.stringify({ type: 'client-request', rpcId: 'p', method: 'session/list', payload: { args: { _request: { limit: 1 } } } }),
    cookie,
  })
  const sessionId = pinned !== '' ? pinned : JSON.parse(body.body).result?.value?.items?.[0]?.sessionId
  say(`    （后续调用用的 sessionId：${sessionId === undefined ? '拿不到' : pinned !== '' ? '命令行指定' : '列表第一条'}）`)
  say()

  say('## 2 · 复杂对象过 wire：Host 签名收 Agent，Client 只发 agentId')
  if (sessionId !== undefined) {
    show('  fileReferences/list  agentId=真实值  query="tools/co"',
      await rpc(cookie, 'fileReferences/list', { agentId: sessionId, query: 'tools/co' }))
  }
  show('  fileReferences/list  agentId=全零 UUID（lookup 解析不到）',
    await rpc(cookie, 'fileReferences/list', { agentId: 'session-00000000-0000-0000-0000-000000000000', query: 'a' }))
  say()

  say('## 3 · 失败面收敛：同一个信封，不同的码')
  show('  缺参数  session/state { }', await rpc(cookie, 'session/state', {}))
  show('  多参数  session/state { request, extra }',
    await rpc(cookie, 'session/state', { request: { sessionId: 'x' }, extra: 1 }))
  show('  类型错  session/state { request: { sessionId: 123 } }',
    await rpc(cookie, 'session/state', { request: { sessionId: 123 } }))
  show('  端点与方法不符  POST /api/session/state + method=session/list',
    await rpc(cookie, 'session/state', { _request: { limit: 1 } }, { method: 'session/list' }))
  show('  信封本身不合法（少 type/rpcId/method）',
    await rpc(cookie, 'session/state', undefined, { rawBody: JSON.stringify({ args: {} }) }))
  say()

  say('## 4 · 不是 Remote 的东西不冒充 Remote：不存在的端点直接 404')
  show('  POST /api/session/nosuch', await rpc(cookie, 'session/nosuch', {}))
  say()

  say('## 5 · 流走另一个通道：同一个 /api 上的 WebSocket')
  const mux = await upgrade('/api/remote.mux', cookie)
  say(`  GET /api/remote.mux  Upgrade: websocket\n    → ${mux.status}`)
  const muxNoCookie = await upgrade('/api/remote.mux', '')
  say(`  GET /api/remote.mux  无 cookie\n    → ${muxNoCookie.status}`)
  say()

  console.log(lines.join('\n'))
}

main().catch((error) => {
  console.error(error)
  process.exit(1)
})
