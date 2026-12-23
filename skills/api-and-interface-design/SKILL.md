---
name: api-and-interface-design
description: 设计稳定、难被误用的接口。设计 API、模块边界、组件参数或任何对外契约时使用。
---

# 设计接口

接口要让正确用法容易、错误用法困难。REST、GraphQL、内部模块、组件参数（props）、函数签名都算接口。

## 步骤

1. 先写清调用方要完成的事，再定路径、参数和返回值。先定契约（contract），再写实现。
2. 公开出去的行为都会被人依赖，包括错误文字、顺序和未写进文档的细节。这叫 Hyrum's Law。只暴露打算长期维持的部分。
3. 同一时间尽量只保留一种现行版本（one-version rule），用扩展代替并行分叉。
4. 错误要能让调用方分支处理，并给出结构化错误（structured error）。输入在边界按 schema 校验。
5. 会重试的写入要做成幂等（idempotent），必要时用幂等键（idempotency key）。列表接口要分页（pagination）。
6. 改已有公开接口时，先看现有调用方，再决定扩展还是走迁移。
7. 把契约写下来：字段、必填、错误、兼容性。

跨函数边界的内部形状，可同时走 `architect`。要删除旧接口时，走 `deprecation-and-migration`。

## 验证

- 调用方能只靠契约使用，不必读实现
- 错误和边界输入有明确处理
- 破坏性变更（breaking change）已经标出，并有迁移办法
