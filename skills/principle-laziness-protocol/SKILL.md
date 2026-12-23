---
name: principle-laziness-protocol
description: 重构、评估 diff 大小，或想加抽象、层次、信号传递时使用。偏向删除，以及能解决问题的最小改动。
disable-model-invocation: true
---

# 最小改动

何时使用：重构、评估 diff 大小，或想加抽象（abstraction）、层次、信号传递（signal threading）时使用。偏向删除，以及能解决问题的最小改动。

同一个决定只放在一处（source of truth）。需要多处使用时，从这一处读出结果，再往下传。

改动能解决问题就停。更少的行胜过为了看起来完整而加的样板（boilerplate）。想加一层包装、一层抽象或一条新通道时，先问：删掉现有多余部分之后，这个问题还在不在。
