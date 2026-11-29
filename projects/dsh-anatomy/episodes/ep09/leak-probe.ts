/**
 * EP09 现场探针 —— 可逆的世界：热重载凭什么不漏
 *
 * 运行（在本工程目录 projects/ep09-生命周期）：
 *   npx tsx probe/leak-probe.ts
 *
 * 依赖：/Users/cyx/repo/deepseek-harness 里 vendored 的 cordis 源码（相对路径导入）。
 * 三段对照共用同一台机器：
 *   1) 裸 timer：apply 里直接 setInterval，不经 ctx.effect —— 重挂载一轮就多一份回调
 *   2) effect timer：ctx.effect() 登记并交出 disposer —— 每轮重挂载前先逆序清理，永远只有一份
 *   3) PENDING：inject 一个没人提供的名字 —— apply 从不运行，且没有任何报错
 *
 * 重挂载用 fiber.restart()：按当前配置先 dispose（所有 disposer 逆序回卷）再重新加载，
 * 与 dsh-hmr 的「registry.delete → await 卸载 → 加载新代码」是同一条路径。
 */
import { Context, FiberState } from '../../../../deepseek-harness/vendor/cordis/src/index.ts'

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms))

/** 每个场景一份独立的 tick 台账：哪个实例在哪个窗口还活着。id 带场景前缀，跨场景泄漏一眼可辨。 */
function makeLedger() {
  const alive = new Set<string>()
  const tick = (id: string, round: number) => {
    alive.add(id)
    console.log(`    tick ← ${id}${round ? `（第 ${round} 轮窗口）` : ''}`)
  }
  return { alive, tick }
}

/** 采样窗口：清空台账 → 等待 → 报出窗口内 tick 过的实例集合。 */
async function sample(alive: Set<string>, ms: number) {
  alive.clear()
  await sleep(ms)
  return [...alive].sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))
}

let nextId = 0

/** 同一插件两种写法：useEffect=false 时裸用 setInterval。 */
function makePlugin(scene: string, useEffect: boolean, tick: (id: string, round: number) => void) {
  return (ctx: Context) => {
    const id = `${scene}-${++nextId}`
    console.log(`  [apply] 实例 ${id} 开始运行${useEffect ? '（ctx.effect 登记）' : '（裸 timer，没人管它）'}`)
    if (useEffect) {
      ctx.effect(() => {
        const timer = setInterval(() => tick(id, 0), 200)
        return () => {
          clearInterval(timer)
          console.log(`  [disposer] 实例 ${id} 被清理`)
        }
      })
    } else {
      setInterval(() => tick(id, 0), 200)
    }
  }
}

async function scenario(scene: string, label: string, useEffect: boolean) {
  console.log(`\n=== ${label} ===`)
  nextId = 0
  const { alive, tick } = makeLedger()
  const ctx = new Context()
  const fiber = ctx.plugin(makePlugin(scene, useEffect, tick))
  await fiber.await()
  const seen: string[][] = []
  for (let round = 1; round <= 3; round++) {
    const live = await sample(alive, 450)
    seen.push(live)
    console.log(`  [第 ${round} 次采样] 窗口内 tick 的实例：[${live.join(', ')}]`)
    if (round < 3) {
      console.log('  [重挂载] restart：先卸载旧实例，再按当前配置加载')
      await fiber.restart()
    }
  }
  const counts = seen.map(list => list.length).join(' → ')
  console.log(`  [汇总] 三次采样的活跃回调数：${counts}`)
  await fiber.dispose()
  await ctx.dispose?.()
  return counts
}

const leaky = await scenario('A', '对照 A：裸 timer（不经 ctx.effect）', false)
const clean = await scenario('B', '对照 B：ctx.effect 交出 disposer', true)

console.log('\n=== 对照 C：inject 不满足，停在 PENDING ===')
const ctx = new Context()
const pending = ctx.plugin({
  inject: ['definitely-not-provided'],
  apply: () => {
    console.log('  这一行永远不会被执行')
  },
})
await sleep(300)
const state = (pending as any).state
console.log(`  [fiber state] ${state === FiberState.PENDING ? 'PENDING —— apply 从未运行，进程无任何报错' : String(state)}`)
await (pending as any).dispose()

console.log(`\n[结论] 裸 timer 三轮采样 ${leaky}；effect 三轮采样 ${clean}；缺依赖的插件停在 PENDING 静默等待。`)
process.exit(0)
