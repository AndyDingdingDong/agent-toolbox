# agent-toolbox

仓库地址：https://github.com/AndyDingdingDong/agent-toolbox

`agent-toolbox` 是一套中文技能工具箱。它按开发生命周期选择技能，在对应步骤读取开发原则，需求不清时先访谈，模型输出遵循 humanizer 全局规则。完成需求、修完 bug、改完代码之后，够格的教训会留下，下次还能读到。

技能名用英文，正文和标题用中文。`/` 菜单里显示的是英文技能名。软件工程里已经通用的术语，例如 lint、CI、PR、diff、API、ADR，在技能正文里直接写出或在括号中注明。

## 它怎么工作

1. 非琐碎任务先读 [`using-agent-toolbox`](skills/using-agent-toolbox/SKILL.md)，按决策树选当前阶段的技能。
2. 需求不清时走 [`clarify-then-build`](skills/clarify-then-build/SKILL.md)：分轮提问、记下术语和设计、复述写在回复正文里，再等用户手动回复确认。
3. 任务技能按生命周期推进：想法、规格、计划、实现、测试、调试、审查、上线。
4. [`using-agent-toolbox`](skills/using-agent-toolbox/SKILL.md) 列出 24 条原则各自的使用范围。某一步碰到其中一条时，再读对应的 `principle-*` 技能。
5. 完成需求、修完 bug、改完代码并验证后，评估 [`continual-learn`](skills/continual-learn/SKILL.md)。会话里出现反复摩擦、绕路或纠正时，也评估它。
6. 写回复和改代码时，遵守工具箱提供的 humanizer 全局规则。整理已有稿件时，再点名 [`humanizer`](skills/humanizer/SKILL.md)。

不知道从哪开始时，点名 [`agent-toolbox-help`](skills/agent-toolbox-help/SKILL.md)。

## 安装

把 `skills/` 下的每个技能目录复制到用户技能目录。Agents Window 和 Terminal UI 都会读这个位置：

```text
~/.agents/skills/<skill-name>/
```

自动学习 hook：

```text
~/.agents/hooks/continual-learn-stop.py
```

在用户级 `~/.cursor/hooks.json` 的 `stop` 事件里调用：

```text
python ~/.agents/hooks/continual-learn-stop.py
```

全局规则：

- Terminal UI：把 `rules/humanizer.md` 和 `rules/humanizer-code.md` 放到 `~/.grok/rules/`，并让 `~/.grok/AGENTS.md` 指向它们。
- Agents Window：把同样两份规则正文贴进 Customize 的 User Rules。第一行用短标题，下面空一行再写正文。

## 技能一览

| 阶段 | 技能 |
|---|---|
| 入口 | `using-agent-toolbox`、`agent-toolbox-help` |
| 定义 | `clarify-then-build`、`idea-refine`、`spec-driven-development`、`constraint-driven-development` |
| 计划 | `planning-and-task-breakdown` |
| 实现 | `incremental-implementation`、`architect`、`prototype`、`frontend-ui-engineering`、`api-and-interface-design`、`context-engineering`、`source-driven-development`、`doubt-driven-development` |
| 验证 | `test-driven-development`、`browser-testing-with-devtools`、`debugging-and-error-recovery`、`hillclimb` |
| 审查 | `code-review-and-quality`、`code-simplification`、`security-and-hardening`、`performance-optimization`、`accessibility-engineering` |
| 交付 | `git-workflow-and-versioning`、`ci-cd-and-automation`、`babysit`、`deprecation-and-migration`、`documentation-and-adrs`、`observability-and-instrumentation`、`shipping-and-launch` |
| 闭环 | `continual-learn` |
| 文风 | `humanizer` |
| 原则 | 24 个 `principle-*` 技能 |

原则技能默认不自动上场。使用范围写在总入口里。当前步骤碰到某条范围后，再读对应全文。

`GLOSSARY.md`、`SPEC.md`、`docs/adr/`、`docs/solutions/`、`tasks/` 这类本地记忆文件不入库，由 `.gitignore` 排除。

## 许可

本仓库使用 [MIT License](./LICENSE)。参考来源见 [NOTICE.md](./NOTICE.md)。
