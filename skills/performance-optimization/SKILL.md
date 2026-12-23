---
name: performance-optimization
description: 先测量再优化前端、后端、查询或数据库性能。已有性能要求、怀疑回退、或剖析已经指出瓶颈时使用。没有证据时不要先做性能改写。
---

# 先测量再优化

没有测量的性能改动是在猜。先找出真正慢的地方，改完再测一次。没有证据就先改，叫过早优化（premature optimization）。

网页可参考这些常见目标（Core Web Vitals）：最大内容绘制（LCP）不超过 2.5 秒，交互到下一次绘制（INP）不超过 200 毫秒，累计布局偏移（CLS）不超过 0.1。项目自己有数字时，用项目的数字。

## 步骤

1. 写下要改善的指标和测量办法。
2. 在接近真实的负载下测出基线（baseline）。
3. 用剖析（profiling）或计数找出瓶颈（bottleneck）。前端可看 Lighthouse 或 DevTools；真实用户数据叫 RUM。数据库先查有没有 N+1 查询，以及查询有没有合适的索引（index）。包体积（bundle size）、懒加载（lazy loading）和缓存（cache）只在测量证明它们是瓶颈时再改。
4. 只改测量证明要紧的地方。规格里若写了响应时间 SLA，按那个数字判断。
5. 再测一次，并确认行为没有坏。延迟对照 p95。
6. 需要多轮改进时，走 `hillclimb`。解释数字时走 `principle-explain-the-number`。

## 验证

- 有改前改后的测量
- 改动对准已证实的瓶颈
- 功能和回归检查（regression）仍然通过
