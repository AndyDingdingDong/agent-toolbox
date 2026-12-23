---
name: principle-separate-before-serializing-shared-state
description: 并发参与者可能写同一个文件、分支、键或对象时使用。先拆开共享，只有确实只能有一个写入者时再排队。
disable-model-invocation: true
---

# 先拆开共享写入

何时使用：并发参与者（concurrent actors）可能写同一个文件、分支、键或对象时使用。先拆开共享，只有确实只能有一个写入者时再串行化（serialize）。

多个参与者可能写同一处状态时，先问他们是不是必须写同一个对象。默认给每个参与者自己的文件、键、分支或目录，读的时候再合并。

两个工作者各自改同一个状态文件里的不同字段，仍然是共享写入。

只有“只能有一个写入者”本身就是不变量（invariant）时，才加锁、用锁文件（lockfile）、单写入者或比较后交换（compare-and-swap）。先看到共享冲突就加锁，通常说明还没拆开。口头约定不能代替并发控制。
