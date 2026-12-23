---
name: principle-boundary-discipline
description: 接线校验、错误处理或框架适配时使用。守卫放在系统边界；内部信任已经收窄的类型。
disable-model-invocation: true
---

# 边界上把关

何时使用：接线校验、错误处理或框架适配时使用。守卫（guard）放在系统边界（boundary）；内部信任已经收窄的类型。

数据跨过 CLI、配置、网络或外部 API 时，在边界上校验、收窄类型、处理错误。进入内部之后，信任已经收窄的类型，不要到处重复判空。

在边界把原始数据解析（parse）成领域类型。业务逻辑放在不依赖框架的纯函数（pure function）里，调用它们的外壳（shell）保持薄。

先问：这些数据此刻是否正在跨边界。没有跨边界，这次校验就是多余的。
