/**
 * EP07.1 现场探针 —— 名字的三个阶段
 *
 * 运行（在本工程目录 projects/ep07.1-名字的三副面孔）：
 *   npx tsx probe/position-probe.ts
 *
 * 依赖：/Users/cyx/repo/deepseek-harness 里 vendored 的 cordis 源码（相对路径导入）。
 * 三段输出对应 F3（装配期）、F4（使用期）、F5（隔离作用域）。
 */
import { Context, Service } from '../../../../deepseek-harness/vendor/cordis/src/index.ts'

class Demo extends Service {
  constructor(ctx: Context, tag: string) {
    super(ctx, 'demo')
    ;(this as any).tag = tag
  }
}

// ── 1 装配期：一格只容一个实现 ─────────────────────────────
const one = new Context()
await one.plugin(Demo, 'first')
try {
  await one.plugin(Demo, 'second')
} catch (error) {
  console.log('[1] 第二个实现 →', (error as Error).message)
}

// ── 2 使用期：同一个名字，两种读法 ─────────────────────────
async function sibling(ctx: Context) {
  try {
    console.log('[2a] 未声明 inject 直接读 →', (ctx as any).demo)
  } catch (error) {
    console.log('[2a] 未声明 inject 直接读 →', (error as Error).message)
  }
  console.log('[2b] ctx.get 查表 →', (ctx.get as any)('demo')?.tag)
}

const two = new Context()
await two.plugin(Demo, 'provided')
await two.plugin(sibling)

// ── 3 隔离作用域：同一个名字，两份实现共存 ─────────────────
const root = new Context()
await root.plugin(Demo, 'root-impl')
const child = root.isolate('demo')
await (child as any).plugin(Demo, 'child-impl')
console.log('[3] root 看到 →', (root as any).demo?.tag, '｜ child 看到 →', (child as any).demo?.tag)
