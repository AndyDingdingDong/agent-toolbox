---
name: principle-migrate-callers-then-delete-legacy-apis
description: 引入新的内部 API、旧调用方还在时使用。同一波里改完调用方并删掉旧 API。
disable-model-invocation: true
---

# 迁完调用方再删旧接口

何时使用：引入新的内部 API、旧调用方还在时使用。同一波里改完调用方并删掉旧 API（legacy API）。

新的内部 API 落地时，把旧调用方一起改过去，并在同一波删除旧 API。不要长期留一层兼容转发。

测试改成断言新契约（contract）。只保护旧实现细节的测试一并删掉。

没有外部使用者依赖旧 API、项目也能接受这次协同的破坏性变更（breaking change）时，按这条做。若有外部使用者，改走废弃和迁移流程。
