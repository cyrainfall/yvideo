# CONTENT — 拆开 DSH · EP08《事件》

> 屏上内容的唯一载体：**这里没有的字，frame HTML 里不许出现。**
> 先写这里 → `make content` → `make stills` 看图 → `make content-approve` → 再写 HTML。
> 反过来做（先写 HTML 再回头想内容）是这一集最贵的返工。
>
> 核对根：/Users/cyx/repo/deepseek-harness
> 出处写法：`文案`（写作判断）· `固定`（模板件）· `FACTS:表/行` · `采集:路径` · `生成:路径` · `文件:行`

## 封面

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| c-01 | 版记 | 拆开 DSH | 固定 |
| c-02 | 标注 | EP.08 · 第二季 | 固定 |
| c-03 | 要点 | EVENT BUS / 事件分发 | 自有:封面英文母题，正文没有这串字 |
| c-04 | 标题 | 事件 | 固定 |
| c-05 | 副标 | 一百条事件，五种发法，为什么只有一条 bail | 文案 |
| c-06 | 代码 | emit | 文案 |
| c-07 | 代码 | waterfall | 文案 |
| c-08 | 代码 | serial | 文案 |
| c-09 | 代码 | parallel | 文案 |
| c-10 | 代码 | bail | 文案 |
| c-11 | 代码 | next() | 文案 |
| c-12 | 标注 | S02E02 · 三域 / 五法 / 一张表 | 固定 |

## F1 谁也不认识谁

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f01-01 | 标题 | 谁也不认识谁 | 文案 |
| f01-02 | 副标 | 插件之间，没有一根 import 的线。 | 文案 |
| f01-03 | 标注 | 01 两个插件，互不引用 | 固定 |
| f01-04 | 代码 | tool-bash | 文案 |
| f01-05 | 代码 | fs-observation-policy | 文案 |
| f01-06 | 代码 | fs/write-intent | 文案 |
| f01-07 | 要点 | 一个发文件事件，一个在旁边听 | 文案 |
| f01-08 | 要点 | 不喊人，喊事件名 | 文案 |
| f01-09 | 引用 | packages/fs/fs/src/index.ts:67 | 文件:packages/fs/fs/src/index.ts:67 |

## F2 三种事件，寿命不同

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f02-01 | 标题 | 三种事件，寿命不同 | 文案 |
| f02-02 | 标注 | 01 会话事件 | 固定 |
| f02-03 | 代码 | session/event | 文案 |
| f02-04 | 要点 | 追加进日志，重开进程还在 | 文案 |
| f02-05 | 标注 | 02 Agent 事件 | 固定 |
| f02-06 | 代码 | agent/pre-step | 文案 |
| f02-07 | 要点 | 实时协调，进程停了就没了 | 文案 |
| f02-08 | 标注 | 03 能力事件 | 固定 |
| f02-09 | 代码 | fs/write-intent | 文案 |
| f02-10 | 要点 | 不进历史，只给别的包一道门 | 文案 |
| f02-11 | 要点 | 寿命不同，用法就不同 | 文案 |
| f02-12 | 引用 | docs/architecture.zh.md:73-74 | 文件:docs/architecture.zh.md:73-74 |

## F3 为什么不直接调用

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f03-01 | 标题 | 为什么不直接调用 | 文案 |
| f03-02 | 要点 | 直接调用：import 对方，还得认识它 | 文案 |
| f03-03 | 要点 | 事件：只认一个名字 | 文案 |
| f03-04 | 代码 | fs/write-intent | 文案 |
| f03-05 | 要点 | 发的人不知道谁在听 | 文案 |
| f03-06 | 要点 | 听的人不需要认识发的人 | 文案 |
| f03-07 | 要点 | fs-observation-policy 挂在文件事件上 | 文案 |
| f03-08 | 要点 | 策略不改工具源码 | 文案 |
| f03-09 | 引用 | docs/capability-seams.zh.md:811 | 文件:docs/capability-seams.zh.md:811 |
| f03-10 | 引用 | packages/fs/fs/src/index.ts:67 | 文件:packages/fs/fs/src/index.ts:67 |

## F4 五种发法：旁听、扇出、接力

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f04-01 | 标题 | 五种发法：旁听、扇出、接力 | 文案 |
| f04-02 | 标注 | 01 旁听 | 固定 |
| f04-03 | 代码 | emit | 文案 |
| f04-04 | 要点 | 喊一声就走，不等回话 | 文案 |
| f04-05 | 标注 | 02 扇出 | 固定 |
| f04-06 | 代码 | parallel | 文案 |
| f04-07 | 要点 | 所有人一起跑，全部等完 | 文案 |
| f04-08 | 标注 | 03 接力 | 固定 |
| f04-09 | 代码 | serial | 文案 |
| f04-10 | 要点 | 一个一个问，第一个答案截断 | 文案 |
| f04-11 | 引用 | vendor/cordis/src/events.ts:207-238 | 文件:vendor/cordis/src/events.ts:207-238 |

## F5 五种发法：抢答与洋葱

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f05-01 | 标题 | 五种发法：抢答与洋葱 | 文案 |
| f05-02 | 标注 | 04 抢答 | 固定 |
| f05-03 | 代码 | bail | 文案 |
| f05-04 | 要点 | serial 的同步版，不等异步 | 文案 |
| f05-05 | 标注 | 05 洋葱 | 固定 |
| f05-06 | 代码 | waterfall | 文案 |
| f05-07 | 要点 | 一层包一层，每层都拿到 | 文案 |
| f05-08 | 代码 | next() | 文案 |
| f05-09 | 要点 | 传下去是继续，不传是否决 | 文案 |
| f05-10 | 要点 | 改写结果，或者当场否决 | 文案 |
| f05-11 | 引用 | vendor/cordis/src/events.ts:250 | 文件:vendor/cordis/src/events.ts:250 |

## F6 怎么选，只问两个问题

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f06-01 | 标题 | 怎么选，只问两个问题 | 文案 |
| f06-02 | 要点 | 要不要等结果？ | 文案 |
| f06-03 | 要点 | 要不要用返回值？ | 文案 |
| f06-04 | 代码 | emit | 文案 |
| f06-05 | 要点 | 不等，也不用 | 文案 |
| f06-06 | 代码 | parallel | 文案 |
| f06-07 | 要点 | 等全部，不用 | 文案 |
| f06-08 | 代码 | serial | 文案 |
| f06-09 | 要点 | 等第一个，用它 | 文案 |
| f06-10 | 代码 | bail | 文案 |
| f06-11 | 要点 | 只认同步 | 文案 |
| f06-12 | 代码 | waterfall | 文案 |
| f06-13 | 要点 | 每层都能插手 | 文案 |
| f06-14 | 金句 | 这不是风格，是契约 | 文案 |

## F7 一百条事件，五种分布

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f07-01 | 标题 | 一百条事件，五种分布 | 文案 |
| f07-02 | 数据 | 100 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-03 | 要点 | 已经声明的事件 | 文案 |
| f07-04 | 数据 | 66 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-05 | 代码 | emit | 文案 |
| f07-06 | 数据 | 22 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-07 | 代码 | waterfall | 文案 |
| f07-08 | 数据 | 9 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-09 | 代码 | parallel | 文案 |
| f07-10 | 数据 | 2 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-11 | 代码 | serial | 文案 |
| f07-12 | 数据 | 1 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-13 | 代码 | bail | 文案 |
| f07-14 | 数据 | 37 | 采集:demo/receipts-s2/E02-events/matrix-count.txt |
| f07-15 | 要点 | 挂在会话事件上的监听者 | 文案 |
| f07-16 | 要点 | 表从类型里生成，不是手抄 | 文案 |
| f07-17 | 引用 | docs/event-producer-consumer.zh.md:12 | 文件:docs/event-producer-consumer.zh.md:12 |

## F8 bail 为什么只有一处

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f08-01 | 标题 | bail 为什么只有一处 | 文案 |
| f08-02 | 代码 | webserver/authorize | 文案 |
| f08-03 | 要点 | 请求进来，先问一句：放不放 | 文案 |
| f08-04 | 要点 | 第一个决定，短路整条路径 | 文案 |
| f08-05 | 要点 | 全库唯一一条 bail | 文案 |
| f08-06 | 引用 | packages/host/webserver/src/index.ts:60 | 文件:packages/host/webserver/src/index.ts:60 |
| f08-07 | 引用 | docs/event-producer-consumer.zh.md:98 | 文件:docs/event-producer-consumer.zh.md:98 |
| f08-08 | 金句 | 稀缺不是巧合，是设计 | 文案 |

## F9 漏掉的那一次调用

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f09-01 | 标题 | 漏掉的那一次调用 | 文案 |
| f09-02 | 要点 | 观察者忘了调 next | 文案 |
| f09-03 | 代码 | next() | 文案 |
| f09-04 | 数据 | 下游 0 次 | 采集:demo/receipts-s2/E02-events/waterfall-veto.txt |
| f09-05 | 数据 | 内置 0 次 | 采集:demo/receipts-s2/E02-events/waterfall-veto.txt |
| f09-06 | 要点 | 没有任何报错 | 文案 |
| f09-07 | 要点 | 功能就是不生效 | 文案 |
| f09-08 | 引用 | demo/receipts-s2/E02-events/waterfall-veto.txt | 采集:demo/receipts-s2/E02-events/waterfall-veto.txt |
| f09-09 | 金句 | 只观察，就必须把 next 交出去 | 文案 |
| f09-10 | 标注 | 观察者 | 固定 |
| f09-11 | 标注 | 下游 | 固定 |
| f09-12 | 标注 | 内置 | 固定 |

## F10 带走什么

| id | 角色 | 屏上文字 | 出处 |
|---|---|---|---|
| f10-01 | 标题 | 带走什么 | 文案 |
| f10-02 | 判据 | 先问要不要结果，再选发法 | 文案 |
| f10-03 | 要点 | 谁活多久 | 文案 |
| f10-04 | 要点 | 话怎么传 | 文案 |
| f10-05 | 要点 | 全库有几条 | 文案 |
| f10-06 | 要点 | 插件不互相认识，靠名字协作 | 文案 |
| f10-07 | 要点 | 下一集：生命周期 | 文案 |
| f10-08 | 标注 | NEXT · EP.09 | 固定 |
