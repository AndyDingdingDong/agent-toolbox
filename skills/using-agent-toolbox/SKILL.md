---
name: using-agent-toolbox
description: 按开发生命周期选择工具箱里的技能，并在对应步骤读取开发原则。会话开始、或需要判断当前工作该走哪条流程时使用。这是本工具箱的总入口。
---

# 使用 agent-toolbox

先判断当前任务处在哪一段，再打开对应技能。原则不负责分流，只在某一步碰到触发条件时约束做法。

## 决策树

```
任务到来
 ├── 还不知道要什么，或需求缺目标、范围、完成标准？ → clarify-then-build
 ├── 已有粗想法，需要几种方向？ → idea-refine
 ├── 新项目、新功能、重大改动，还没有规格？ → spec-driven-development
 ├── 还没有成文的质量门槛？ → constraint-driven-development
 ├── 已有规格，需要拆任务？ → planning-and-task-breakdown
 ├── 需要先验证一个设计决定，再写正式代码？ → prototype
 ├── 改动跨过函数边界，形状还没定？ → architect
 ├── 正在写代码？ → incremental-implementation
 │    ├── UI？ → frontend-ui-engineering
 │    ├── API 或模块边界？ → api-and-interface-design
 │    ├── 上下文不够或输出质量下降？ → context-engineering
 │    ├── 框架写法需要对照官方文档？ → source-driven-development
 │    └── 风险高或不熟的代码？ → doubt-driven-development
 ├── 正在写或跑测试？ → test-driven-development
 │    └── 在浏览器里跑？ → browser-testing-with-devtools
 ├── 坏了？ → debugging-and-error-recovery
 ├── 要对着一个指标持续改进？ → hillclimb
 ├── 在审查代码？ → code-review-and-quality
 │    ├── 太复杂？ → code-simplification
 │    ├── 安全？ → security-and-hardening
 │    ├── 性能？ → performance-optimization
 │    └── 无障碍？ → accessibility-engineering
 ├── 提交或分支？ → git-workflow-and-versioning
 ├── CI/CD？ → ci-cd-and-automation
 ├── 要把已有 PR 推到可合并？ → babysit
 ├── 废弃或迁移？ → deprecation-and-migration
 ├── 写文档或 ADR？ → documentation-and-adrs
 ├── 加日志、指标、告警？ → observability-and-instrumentation
 └── 部署上线？ → shipping-and-launch
```

拿不准、任务非琐碎、又还没有规格时，先走 `clarify-then-build`；意图确认后再写规格。

## 原则怎么用

24 条原则各自有触发条件。没碰到条件，就先放着。真正用到某条时，先读该 `principle-*` 技能全文，再按它改当前这一步的选择。

回复里只引用本会话读过全文的原则，并写明它改了哪一个具体选择。

原则和当前技能冲突时，以当前技能写明的例外为准。例如 `prototype` 阶段可以先不管最小改动；`clarify-then-build` 进行中，产品选择留给用户，不套用“可逆就先做”。

## 共用纪律

1. 开工前先检查有没有适用技能。
2. 技能是按顺序走完的流程，验证步骤不能跳。
3. 一次任务可以串多个技能。
4. 先说出假设。含糊处不要悄悄补全。
5. 规格和现有代码冲突时先停下来问。
6. 方案有明显问题时直接说，并给出替代做法。
7. 只改被要求的范围。
8. 用测试、构建输出或运行时数据证明完成。

## 完整功能的常见顺序

`clarify-then-build` → `idea-refine`（需要时）→ `spec-driven-development` → `planning-and-task-breakdown` → `architect`（需要时）→ `incremental-implementation` → `test-driven-development` → `code-review-and-quality` → `git-workflow-and-versioning` → `shipping-and-launch`

修一个 bug 通常只需要：`debugging-and-error-recovery` → `test-driven-development` → `code-review-and-quality`。

模型输出始终遵守 humanizer 全局规则。用户点名整理已有稿件时，再运行 `humanizer`。
