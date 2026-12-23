---
name: principle-type-system-discipline
description: 设计类型、审查函数签名，或在静态类型语言里写代码时使用。让非法状态难以表示，外部数据在边界解析（parse）。
disable-model-invocation: true
---

# 让类型挡住非法状态

何时使用：设计类型、审查函数签名，或在静态类型语言里写代码时使用。让非法状态难以表示（illegal states unrepresentable），外部数据在边界解析（parse）。

让类型系统拒绝不可能的状态、含义不同却共用一种原始类型的参数，以及没有处理完的分支（exhaust variants）。

两个参数类型相同但含义不同时，给它们各自的类型（brand），并在创建时验证一次。JSON、RPC、命令行参数、配置、环境变量和数据库行，先在边界解析成带类型的模型。

某份 schema 已经拥有这个形状时，从它派生类型，不要再手写一份平行定义。
