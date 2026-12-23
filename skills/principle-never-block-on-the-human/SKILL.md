---
name: principle-never-block-on-the-human
description: 想对可逆工作询问“我该不该做”时使用。先做完并展示结果，让人事后纠正。
disable-model-invocation: true
---

# 可逆工作先做再给看

何时使用：想对可逆（reversible）工作询问“我该不该做”时使用。先做完并展示结果，让人事后纠正。

人通常是事后看结果。代码改动可以回退、可以审查时，先做合理决定，再把结果给人看。

不可逆操作仍要先确认：强制推送（force-push）到共享分支、删除生产数据、对外发送消息。产品方向由人来定。

`clarify-then-build` 正在问需求和范围时，这条原则让路。需求还没确认，不要用“可逆”当作跳过提问的理由。
