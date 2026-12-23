---
name: principle-outcome-oriented-execution
description: 有明确阶段边界的计划内重写或迁移时使用。朝目标结构收敛，不为了中间每一步都平滑而留下一次性兼容代码。
disable-model-invocation: true
---

# 朝目标状态推进

何时使用：有明确阶段边界的计划内重写或迁移时使用。朝目标结构收敛，不为了中间每一步都平滑而留下一次性兼容代码。

计划内的重写和迁移，优先保证最后的目标状态完整。中间某一步暂时不平滑，只要范围清楚、能退回（reversible），就可以接受。

不要为了让过渡期看起来一直稳定，再加一层以后还要拆的一次性兼容代码（throwaway compatibility）。迁移过程中，对正在改的区域保留能说明问题的检查。计划结束时，做完整的静态检查（static check）和运行验证（runtime verification）。
