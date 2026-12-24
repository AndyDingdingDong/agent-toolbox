---
name: using-agent-toolbox
description: 按开发生命周期选择工具箱里的技能，并在对应步骤读取开发原则。会话开始、或需要判断当前工作该走哪条流程时使用。这是本工具箱的总入口。完成需求、修完 bug、改完代码并验证后，评估 continual-learn；会话里出现反复摩擦、绕路或纠正时，也评估 continual-learn。
---

# 使用 agent-toolbox

先判断当前任务处在哪一段，再打开对应技能。原则不负责分流，只在某一步碰到触发条件时约束做法。

## 决策树

```
任务到来
 ├── 还不知道要什么，或需求缺目标、范围、完成标准？ → clarify-then-build
 ├── 已有粗想法，需要几种方向？ → idea-refine
 ├── 新项目、新功能、重大改动，还没有规格（spec）？ → spec-driven-development
 ├── 还没有成文的质量门槛（quality bar）？ → constraint-driven-development
 ├── 已有规格（spec），需要拆任务？ → planning-and-task-breakdown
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
 │    └── 无障碍（a11y）？ → accessibility-engineering
 ├── 提交或分支？ → git-workflow-and-versioning
 ├── CI/CD 流水线（pipeline）？ → ci-cd-and-automation
 ├── 要把已有 PR 推到可合并？ → babysit
 ├── 废弃或迁移？ → deprecation-and-migration
 ├── 写文档或 ADR？ → documentation-and-adrs
 ├── 加日志、指标、追踪、告警？ → observability-and-instrumentation
 ├── 部署上线，需要回退（rollback）或分批放量？ → shipping-and-launch
 └── 完成需求、修完 bug、改完代码并验证后，或会话里出现反复摩擦、绕路或纠正，或用户要持续学习？ → continual-learn
```

拿不准、任务非琐碎、又还没有规格时，先走 `clarify-then-build`；意图确认后再写规格。

## 原则怎么用

先按上面的决策树选定当前生命周期技能。原则不负责分流。当前这一步碰到下面某条的使用范围时，再读该 `principle-*` 技能全文，按它改这一步的选择。没碰到使用范围，就先放着。

回复里只引用本会话读过全文的原则，并写明它改了哪一个具体选择。

原则和当前技能冲突时，以当前技能写明的例外为准。例如 `prototype` 阶段可以先不管最小改动；`clarify-then-build` 进行中，产品选择留给用户，不套用“可逆（reversible）就先做”。

### 核心

- `principle-laziness-protocol`：重构、评估 diff 大小，或想加抽象（abstraction）、层次、信号传递（signal threading）时使用。偏向删除，以及能解决问题的最小改动。
- `principle-foundational-thinking`：写逻辑之前使用。选定核心类型和数据结构，安排脚手架（scaffold）和功能的先后，并问清并发参与者（concurrent actors）共享什么。
- `principle-redesign-from-first-principles`：把新需求并进现有设计时使用。按这项需求从一开始就在，来重新看整体形状。
- `principle-attack-the-premise`：两个以上共享同一前提的修复，都没通过同一道检查（gate）时使用。先写下并直接检验这个前提，再写下一个仍假定它的修复。
- `principle-subtract-before-you-add`：安排一次新增、重构或重写的顺序时使用。先去掉死代码（dead code）、多余校验和空引用（stub），再在更简单的底子上加东西。
- `principle-minimize-reader-load`：审查或整理难以追踪的代码时使用。数清从问题到答案要经过几层，以及读者脑子里要记住多少隐藏状态。
- `principle-outcome-oriented-execution`：有明确阶段边界的计划内重写或迁移时使用。朝目标结构收敛，不为了中间每一步都平滑而留下一次性兼容代码。
- `principle-experience-first`：出现产品、交互（UX）或功能范围上的取舍时使用。用户用起来顺，优先于实现省事。
- `principle-exhaust-the-design-space`：碰到代码库里没有先例的新交互或架构决定时使用。先做两到三个对照原型，并排比较后再选定。
- `principle-build-the-lever`：非琐碎的编辑、迁移、分析或检查时使用。做出能完成或证明这项工作的工具（codemod、脚本、生成器），让审查的人可以再跑一遍。

### 结构

- `principle-model-the-domain`：编写有状态逻辑，或代码分支很多、同一形状假设散落在多个文件时使用。把领域规则放进数据结构。
- `principle-boundary-discipline`：接线校验、错误处理或框架适配时使用。守卫（guard）放在系统边界（boundary）；内部信任已经收窄的类型。
- `principle-type-system-discipline`：设计类型、审查函数签名，或在静态类型语言里写代码时使用。让非法状态难以表示，外部数据在边界解析（parse）。
- `principle-make-operations-idempotent`：设计会在崩溃、重启和重试中运行的命令、生命周期步骤或循环时使用。无论上次停在哪，都收敛到同一结果。
- `principle-migrate-callers-then-delete-legacy-apis`：引入新的内部 API、旧调用方还在时使用。同一波里改完调用方并删掉旧 API。
- `principle-separate-before-serializing-shared-state`：并发参与者可能写同一个文件、分支、键或对象时使用。先拆开共享，只有确实只能有一个写入者时再串行化（serialize）。

### 验证

- `principle-prove-it-works`：任务做完、宣布完成之前使用。对照真实产物验证，不把编译通过或自我报告当成完成。
- `principle-fix-root-causes`：调试时使用。把症状追到系统第一次出错的地方（root cause），并在那里修。
- `principle-sequence-verifiable-units`：多步骤工作，以及安排提交和 PR 顺序时使用。每一步都停在可检查的状态，检查通过再做下一步。
- `principle-test-behavior-not-implementation`：编写、修改或保留测试时使用。断言使用者能观察到的行为，不断言实现细节。
- `principle-explain-the-number`：测量之前，以及准备相信、报告或按一个测得的数字行动之前使用。先写清这个数字怎样改变决定，再排除它测到了别的东西。

### 上下文与推进

- `principle-guard-the-context-window`：上下文窗口（context window）正在被大段输出、长文件、反复阅读或扇出（fan-out）计划填满时使用。大批量工作交给子代理（subagent），主线程只留摘要。
- `principle-never-block-on-the-human`：想对可逆工作询问“我该不该做”时使用。先做完并展示结果，让人事后纠正。不可逆操作仍先确认。

### 元原则

- `principle-encode-lessons-in-structure`：发现自己第二次写下同一条指令，或同一类纠正反复出现时使用。把规则做成 lint、metadata flag、运行时检查或脚本。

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

`clarify-then-build` → `idea-refine`（需要时）→ `spec-driven-development` → `planning-and-task-breakdown` → `architect`（需要时）→ `incremental-implementation` → `test-driven-development` → `code-review-and-quality` → `git-workflow-and-versioning` → `shipping-and-launch` → `continual-learn`

修一个 bug 通常只需要：`debugging-and-error-recovery` → `test-driven-development` → `code-review-and-quality` → `continual-learn`。

## 闭环

生命周期工作完成并验证后，评估 `continual-learn`。它只在这次纠正了错误认识、并且教训下次还会用到时才写。普通问答、按原计划顺利完成的改动，不写。

会话里出现反复摩擦、绕路或纠正时，也评估 `continual-learn`。它默认回顾当前对话；用户指定范围时，再读本机上这个仓库相关的历史会话。能检查的教训先写成检查；产品代码仍走上面的生命周期技能。

下次做规格或计划时，先读已有落点和 `docs/solutions/`。

`GLOSSARY.md`、`GLOSSARY-MAP.md`、`SPEC.md`、`spec/`、`docs/adr/`、`docs/solutions/` 和 `tasks/` 是本地记忆，不入库。写入这些路径前，确认它们已在该仓库的 `.gitignore` 里。

模型输出始终遵守 humanizer 全局规则。用户点名整理已有稿件时，再运行 `humanizer`。
