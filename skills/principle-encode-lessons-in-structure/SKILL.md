---
name: principle-encode-lessons-in-structure
description: 发现自己第二次写下同一条指令，或同一类纠正反复出现时使用。把规则做成 lint、metadata flag、运行时检查或脚本。
disable-model-invocation: true
---

# 把教训做成结构

何时使用：发现自己第二次写下同一条指令，或同一类纠正反复出现时使用。把规则做成 lint、metadata flag、运行时检查（runtime check）或脚本。

同一条提醒写到第二次，就不要再加一段文字。改成 lint、类型、运行时检查或脚本，让下次自动拦住。

这条教训如果必须靠判断、没法编码，就把指令写得更显眼，并补一个失败例子（failure mode）。

修复如果已经能靠结构完成，就只做结构修复。反复出现的文字提醒，说明结构还没接住这件事。
