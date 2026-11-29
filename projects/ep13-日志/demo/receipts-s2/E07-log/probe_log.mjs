#!/usr/bin/env node
/**
 * probe_log.mjs — 读一份真实的 JSONL 会话日志，只输出结构与计数，不打印正文。
 *
 * 用法：
 *   node probe_log.mjs <session.vN.jsonl.zstd>            # 完整读
 *   node probe_log.mjs <file> --cut 7                     # 模拟撕裂尾部：砍掉最后 7 字节
 *   node probe_log.mjs <file> --drop-last-frame           # 丢掉最后一个完整帧
 *
 * 只依赖 node:zlib（Node ≥ 22.15 自带 zstd）。不写任何文件。
 */
import { readFileSync } from 'node:fs'
import zlib from 'node:zlib'

const path = process.argv[2]
const cutArg = process.argv.indexOf('--cut')
const cut = cutArg > 0 ? Number(process.argv[cutArg + 1]) : 0
const dropLast = process.argv.includes('--drop-last-frame')

let buf = readFileSync(path)
const originalBytes = buf.length
if (cut > 0) buf = buf.subarray(0, Math.max(0, buf.length - cut))

const MAGIC = 0x28b52ffd
const starts = []
for (let i = 0; i + 4 <= buf.length; i++) if (buf.readUInt32BE(i) === MAGIC) starts.push(i)
if (dropLast && starts.length > 0) {
  buf = buf.subarray(0, starts[starts.length - 1])
  starts.pop()
}
const frameCount = starts.length

const texts = []
let failed = 0
for (let k = 0; k < frameCount; k++) {
  const s = starts[k]
  const e = k + 1 < frameCount ? starts[k + 1] : buf.length
  try {
    texts.push(zlib.zstdDecompressSync(buf.subarray(s, e)))
  } catch {
    failed++
  }
}
const lines = Buffer.concat(texts).toString('utf8').split('\n').filter(l => l.trim().length > 0)
const header = lines.length > 0 ? JSON.parse(lines[0]) : null

const counts = new Map()
let rows = 0
let lastSeq = -1
let contiguous = true
let openTurns = 0
let turnEnds = 0
let accepted = 0
let lastWatermark = null
for (const line of lines.slice(1)) {
  let ev
  try { ev = JSON.parse(line) } catch { break }
  rows++
  if (ev.seq !== lastSeq + 1) contiguous = false
  lastSeq = ev.seq
  counts.set(ev.type, (counts.get(ev.type) ?? 0) + 1)
  if (ev.type === 'turn/start') openTurns++
  if (ev.type === 'turn/end') { openTurns--; turnEnds++ }
  if (ev.type === 'session-log-deepseek/delivery-accepted') { accepted++; lastWatermark = ev.data.throughSeq }
}

console.log(`file            ${path}`)
console.log(`mode            ${dropLast ? 'drop-last-frame' : cut > 0 ? `cut ${cut} bytes` : 'full'}`)
console.log(`bytes           ${buf.length}${cut > 0 ? ` (of ${originalBytes})` : ''}`)
console.log(`frames          ${frameCount} detected, ${failed} failed to decode`)
console.log(`rows            ${rows}`)
console.log(`seq contiguous  ${contiguous}`)
console.log(`open turns      ${openTurns} (turn/end ${turnEnds})`)
console.log(`header          ${JSON.stringify(header)}`)
console.log(`accepted        ${accepted} marks, last throughSeq ${lastWatermark}`)
const top = [...counts.entries()].sort((a, b) => b[1] - a[1])
console.log('event types     ' + top.map(([k, v]) => `${k}:${v}`).join(' '))
