---
name: principle-model-the-domain
description: 编写有状态逻辑，或代码分支很多、同一形状假设散落在多个文件时使用。
disable-model-invocation: true
---

# 把领域放进结构里

何时使用：编写有状态逻辑，或代码分支很多、同一形状假设散落在多个文件时使用。

把领域规则放进数据结构，不要散落在一串条件判断里。合适的结构能让非法状态写不出来（illegal states unrepresentable），并删掉分支。

能用状态机（state machine）就不用互相牵制的布尔值。能用带类型的模型（typed model）就不用一串松散参数。能用映射（map）、登记表（registry）或判别联合（discriminated union），就不要把分支复制到多个文件。能用 reducer 就不要到处直接改状态。访问路径需要时，用索引、队列或规范化集合。

形状已经清楚、范围局部、也不太会再长时，保留直白代码。如果一层抽象只增加转发（indirection）、没有去掉分支或非法状态，就不要加。
