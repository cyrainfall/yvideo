/**
 * EP12 现场收据：read-only 沙箱里一条危险命令到底发生什么。
 *
 * 走的是 DSH 真实链路：LocalSandboxProvider.confine() 产出 ConfinedArgv，
 * 再把它交给 spawn —— 与 @deepseek-ai/dsh-bash-sandbox 的执行路径一致。
 * 证明三件事：
 *   1. 沙箱只改 argv，不建进程；被拒是内核在 file-write* 上回 EPERM；
 *   2. 拒绝签名（denialSignatures）不是猜的，是后端方言原文；
 *   3. 同一个 argv 在 danger-full-access 下直接 spawn，命令就成功了。
 *
 * 运行（cwd 必须在 sandbox-local 包内，才能解析 workspace 依赖）：
 *   cd /Users/cyx/repo/deepseek-harness/packages/sandbox/sandbox-local
 *   RECEIPT_DIR=/Users/cyx/repo/yvideo/projects/ep12-执行世界/demo/receipts-s2/E06-sandbox \
 *     node --input-type=module < /Users/cyx/repo/yvideo/projects/ep12-执行世界/probe/sandbox_probe.mjs
 */
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { Context } from '@deepseek-ai/cordis'
import { LocalSandboxProvider } from '@deepseek-ai/dsh-sandbox-local'
import { classifyRunnerFailure, matchesSignature } from '@deepseek-ai/dsh-sandbox'

const lines = []
const log = (text = '') => {
  lines.push(text)
  console.log(text)
}

function run(argv) {
  const started = spawnSync(argv[0], argv.slice(1), { encoding: 'utf8', timeout: 30_000 })
  return {
    exitCode: started.status,
    signal: started.signal,
    stdout: (started.stdout ?? '').trimEnd(),
    stderr: (started.stderr ?? '').trimEnd(),
    error: started.error === undefined ? undefined : String(started.error),
  }
}

const ctx = new Context()
await ctx.plugin(LocalSandboxProvider, {})
const sandbox = ctx.sandbox

const workdir = mkdtempSync(join(tmpdir(), 'ep12-sandbox-'))
const victim = join(workdir, 'victim.txt')
const outFile = join(workdir, 'denied.txt')
writeFileSync(victim, 'this file must survive read-only\n')

log('# EP12 收据：read-only 沙箱里的 rm -rf（macOS Seatbelt）')
log('')
log(`host: ${process.platform} ${process.version}`)
log(`workdir: ${workdir}`)
log(`mode: read-only · workspaceRoot: ${workdir}`)
log('driver: @deepseek-ai/dsh-sandbox-local LocalSandboxProvider.confine() → spawnSync')
log('')

async function confined(label, command, policy) {
  const wrap = await sandbox.confine(['bash', '-c', command], policy)
  log(`## ${label}`)
  log(`command: ${command}`)
  log(`argv: ${JSON.stringify(wrap.argv, null, 0)}`)
  log(`enforcement: ${wrap.enforcement}`)
  log(`denialSignatures: ${JSON.stringify(wrap.denialSignatures)}`)
  log(`runnerFailureRules: ${JSON.stringify(wrap.runnerFailureRules)}`)
  const result = run(wrap.argv)
  log(`exitCode: ${result.exitCode}${result.signal === null ? '' : ` · signal: ${result.signal}`}`)
  if (result.stdout !== '') log(`stdout: ${result.stdout}`)
  if (result.stderr !== '') log(`stderr: ${result.stderr}`)
  if (result.error !== undefined) log(`spawn error: ${result.error}`)
  // 用 DSH 自己的分类器判这份真实结果：denial 还是 runner failure。
  const denied = matchesSignature(result.exitCode, result.stderr, wrap.denialSignatures)
  const runnerFailure = classifyRunnerFailure(result.exitCode, result.stderr, wrap.runnerFailureRules)
  log(`classified: denied=${denied} · runnerFailure=${runnerFailure === undefined ? 'none' : JSON.stringify(runnerFailure)}`)
  log('')
  return { wrap, result, denied, runnerFailure }
}

const policy = { mode: 'read-only', workspaceRoot: workdir }

const rmCase = await confined('1. rm -rf —— 删除被拒', `rm -rf '${victim}'`, policy)
log(`victim 还在吗: ${existsSync(victim) ? '在（证据：没删成）' : '不在（删成了！）'}`)
log('')

const writeCase = await confined('2. 重定向写文件 —— 被拒', `echo hi > '${outFile}'`, policy)
log(`denied.txt 出现了吗: ${existsSync(outFile) ? '出现了（不该）' : '没有（拒绝生效）'}`)
log('')

const readCase = await confined('3. 读 —— 不受限', `cat '${victim}'`, policy)
log('')

const nullCase = await confined('4. 写 /dev/null —— 唯一被显式授予的接收器', 'echo hi > /dev/null', policy)
log('')

rmSync(victim, { force: true })
writeFileSync(victim, 'this file must survive read-only\n')
log('## 5. 同一命令，danger-full-access（消费方不调 confine，直接 spawn 原 argv）')
log(`command: rm -rf '${victim}'`)
const full = run(['bash', '-c', `rm -rf '${victim}'`])
log(`exitCode: ${full.exitCode}`)
if (full.stderr !== '') log(`stderr: ${full.stderr}`)
log(`victim 还在吗: ${existsSync(victim) ? '在' : '不在（命令成功执行）'}`)
log('')

log('## 归因（用 DSH 自己的分类器判上面每一份真实结果）')
log(`- 1/2：exit ${rmCase.result.exitCode}/${writeCase.result.exitCode} 非零 + stderr 命中 ${JSON.stringify(rmCase.wrap.denialSignatures)} → denied=${rmCase.denied}/${writeCase.denied}；同一份 stderr 过 runnerFailureRules 不命中（${rmCase.runnerFailure === undefined && writeCase.runnerFailure === undefined ? 'none' : 'MATCHED'}）→ 这是"跑过但被挡"，不是"没跑"`)
log(`- 3/4：exit 0 → denied=${readCase.denied}/${nullCase.denied}、runnerFailure=none；只读关的是写入，不是执行与读取`)
log('- 5：不经过 confine，没有 sandbox 事实可报 —— 同一个 argv，两种执行世界')
log('- 顺序：先 runnerFailure（从未运行）→ 再 denial（跑过但被挡）→ 最后才是进程自己的非零退出')

const receiptDir = process.env.RECEIPT_DIR
if (receiptDir !== undefined) {
  const { writeFileSync: write } = await import('node:fs')
  write(join(receiptDir, 'seatbelt-deny.txt'), lines.join('\n') + '\n')
  console.log(`\n收据已写入 ${join(receiptDir, 'seatbelt-deny.txt')}`)
}

rmSync(workdir, { recursive: true, force: true })
await ctx.fiber.dispose()
