/**
 * EP08 现场探针 —— 忘掉 next() 的观察者
 *
 * 运行（在本工程目录 projects/ep08-事件）：
 *   npx tsx probe/waterfall-probe.ts
 *
 * 依赖：/Users/cyx/repo/deepseek-harness 里 vendored 的 cordis 源码（相对路径导入）。
 * 两段对照共用一个事件：观察者调不调 next()，下游与内置行为的次数就是 1 和 0；
 * 忘调的那次没有任何报错，waterfall 只是安静地返回 undefined。
 */
import { Context } from '../../../../deepseek-harness/vendor/cordis/src/index.ts'

type Counts = { observer: number; downstream: number; builtin: number }

async function scenario(label: string, observer: (input: string, next: () => any) => any) {
  const seen: Counts = { observer: 0, downstream: 0, builtin: 0 }
  const ctx = new Context()
  // 先注册的是最外层：观察者
  ;(ctx as any).on('demo/step', (input: string, next: any) => {
    seen.observer += 1
    return observer(input, next)
  })
  // 后注册的是下游
  ;(ctx as any).on('demo/step', async (input: string, next: any) => {
    seen.downstream += 1
    console.log('[下游监听器] 收到', input, '→ 继续')
    return next()
  })
  // 内置行为：waterfall 链条最内层的默认实现
  const builtin = () => {
    seen.builtin += 1
    console.log('[内置行为] 执行')
    return 'builtin-result'
  }
  const result = await (ctx as any).waterfall('demo/step', 'hello', builtin)
  console.log(`[汇总] ${label} → 观察者 ${seen.observer} / 下游 ${seen.downstream} / 内置 ${seen.builtin} / 返回 ${String(result)}`)
}

// 对照 1：观察者调了 next()，链条完整
await scenario('调 next', async (_input, next) => {
  console.log('[观察者] 看到 hello，调 next')
  return next()
})

// 对照 2：观察者忘了 next()，下游与内置行为一起消失，且没有任何报错
await scenario('忘 next', (_input, _next) => {
  console.log('[观察者] 看到 hello，忘了调 next')
  return undefined
})
