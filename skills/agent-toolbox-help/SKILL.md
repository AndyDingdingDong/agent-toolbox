---
name: agent-toolbox-help
description: 介绍 agent-toolbox 怎么用：入口、生命周期、常用技能和原则。只在用户点名或输入 /agent-toolbox-help 时运行。
disable-model-invocation: true
---

# agent-toolbox 使用说明

用户点名后，按他的问题介绍工具箱。先回答怎么用，不要直接开始做他手头的开发任务。

## 先说明这三件事

1. 总入口是 `using-agent-toolbox`。非琐碎任务先按生命周期决策树选技能。
2. 需求不清时走 `clarify-then-build`。它会分轮提问、记下术语和设计、复述写在回复正文里，再等用户手动回复确认。
3. 原则技能默认不自动上场。`using-agent-toolbox` 列出了 24 条原则各自的使用范围。某一步碰到其中一条时，再读对应的 `principle-*` 全文。
4. 完成需求、修完 bug、改完代码并验证后，评估 `continual-learn`。会话里出现反复摩擦、绕路或纠正时，也评估 `continual-learn`。

## 常用点名

```text
/using-agent-toolbox
/clarify-then-build 给内部后台加一个导出订单的按钮
/spec-driven-development
/planning-and-task-breakdown
/incremental-implementation
/test-driven-development
/debugging-and-error-recovery
/code-review-and-quality
/babysit
/continual-learn
/humanizer 整理下面这段文字
/agent-toolbox-help 做新功能时先走哪几个技能？
```

`/` 菜单里用完整技能名。本工具箱不提供 `/spec`、`/plan` 这类短入口。技能正文保留 lint、CI、PR、diff、API、ADR 这类通用术语。

## 按问题指路

- 不知道工具箱怎么用：讲入口、决策树和安装位置。
- 不知道当前任务该用哪个技能：读 `using-agent-toolbox` 的决策树，指出一个当前技能，并说明下一步。
- 问某条原则何时用：先读 `using-agent-toolbox` 里这条原则的使用范围，需要细则时再打开对应 `principle-*`。
- 问 humanizer：日常输出靠全局规则；整理已有稿件时点名 `humanizer`。
- 问怎样留下教训或回顾会话：讲 `continual-learn` 的触发条件、落点和边界。
- 问词汇表、规格、ADR、learning 或任务清单写在哪：说明这些是本地记忆文件，不入库；写入前确认路径已在 `.gitignore` 里。

回答时给出技能名和它负责的那一段。需要原文时，读该技能的 `SKILL.md` 再引用。
