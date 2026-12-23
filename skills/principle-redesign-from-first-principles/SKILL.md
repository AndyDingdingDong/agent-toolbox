---
name: principle-redesign-from-first-principles
description: 把新需求并进现有设计时使用。按这项需求从一开始就在，来重新看整体形状。
disable-model-invocation: true
---

# 按新前提重看设计

何时使用：把新需求并进现有设计时使用。按这项需求从一开始就在，来重新看整体形状。这种做法叫 first principles。

新需求进来时，先读受影响的文件，弄清现在的设计靠什么站住。

然后问：如果一开始就带着这项需求来写，会建成什么样。按这个目标形状改，并把类型、文档、例子、理由说明里的旧说法一起改掉。这种同步改完所有引用，叫 propagate。

先想完整的目标形状，再拆成可交付的小步。不要把新需求硬贴（bolt on）在旧结构外面。
