# 规格：闭环改进与复述确认

## 目标

把 `agent-toolbox` 收成带闭环改进的流程。完成需求、修完 bug、改完代码之后，够格的教训留下，下次还能读到。同时改 `clarify-then-build`：复述必须先写在用户看得见的回复里，再请用户确认。

为什么做：现在的工具箱能按生命周期推进，但结束时不会固定留下教训，也不会回顾会话、改掉环境摩擦。上一轮访谈里，确认表单出现时回复正文没有复述，用户无法先看理解再决定。

## 假设

1. 只新增 `compound` 和 `retro` 两个技能。访谈、文风、调试、审查继续用现有技能。
2. 教训按最便宜落点写入。现有落点是测试、lint、`CONSTRAINTS.md`、ADR、`GLOSSARY.md`、指令文件。这些接不住的推理才写成 `docs/solutions/` 下的 learning。
3. 完成需求、修完 bug、改完代码后自动评估；够格才写。普通问答、按原计划顺利完成的改动不写。用户也可以随时点名。
4. `compound` 和 `retro` 都自动写入。`retro` 自动改的是环境：指令、文档、检查、小脚本。产品代码仍走现有生命周期技能。
5. `retro` 默认回顾当前对话。用户指定范围时，再读本机上这个仓库相关的历史会话。
6. 技能名用英文，正文用中文。不使用 `ce-` 前缀。
7. 这次改完后提交并推送到 `https://github.com/AndyDingdingDong/agent-toolbox`，并更新 `~/.agents/skills/` 里的安装副本。

若其中一条不成立，先改这份规格，再改技能。

## 命令

本仓库是 Markdown 技能库，没有单独的构建、测试或 lint 命令。验收用文件核对和安装副本比对：

```text
# 技能目录与 name 一致，且新增 compound、retro
Get-ChildItem D:\AI\agent-toolbox\skills -Directory | Select-Object Name

# 安装副本与仓库技能正文一致
# 对每个 skills/<name>/SKILL.md 与 ~/.agents/skills/<name>/SKILL.md 做哈希比对

git -C D:\AI\agent-toolbox status -sb
git -C D:\AI\agent-toolbox log -1 --oneline
```

## 目录

- 新增 `skills/compound/SKILL.md`
- 新增 `skills/retro/SKILL.md`
- 修改 `skills/using-agent-toolbox/SKILL.md`：闭环收尾、决策树补上 compound 和 retro
- 修改 `skills/agent-toolbox-help/SKILL.md`、`README.md`、`NOTICE.md`
- 修改 `skills/clarify-then-build/SKILL.md` 和 `skills/clarify-then-build/references/rounds.md`
- 已有 `GLOSSARY.md`、`docs/adr/0001-compound-and-retro-closed-loop.md`
- 运行时产物：各业务仓库自己的落点，以及需要时的 `docs/solutions/`
- `retro` 的本地账本放在业务仓库的 `.context/agent-toolbox/retro/`，并在该仓库尚未忽略时写入 `.gitignore`

## 代码风格

- 技能 `name` 用小写英文和连字符，并与目录名一致
- 正文和标题用中文
- 通用术语直接写或在括号中注明：lint、CI、PR、diff、API、ADR
- 不把 Compound Engineering 的原文搬进本仓库
- `NOTICE.md` 增加 Compound Engineering 作为方法参考，并写明没有收录原文

## 测试策略

本仓库没有单元测试、集成测试或端到端测试套件，也不设覆盖率门槛。

- 单元：无。技能正文用人工核对成功标准。
- 集成：安装后比对仓库与 `~/.agents/skills/` 中对应 `SKILL.md` 的哈希。
- 端到端：无浏览器流程。用一次人工走读确认入口会在完成需求、修 bug、改代码后评估 `compound`，并在需要时运行 `retro`。

## 边界

必须做：

- 新增 `compound`：一次只处理一条已验证教训；先判断是否够格；按测试或 lint、`CONSTRAINTS.md`、learning 的顺序选落点；不够格就什么都不写并说明原因。
- 新增 `retro`：默认读当前对话；指定范围时读本机该仓库相关历史会话；候选必须有记录在案的成本和当前树上仍成立的原因；自动落地够格的环境修复；产品代码问题转给现有生命周期技能。
- `using-agent-toolbox` 把闭环写进常见顺序：生命周期工作完成并验证后评估 `compound`；会话里出现反复摩擦、绕路或纠正时评估 `retro`。
- `clarify-then-build` 写明：复述必须出现在给用户看的回复正文里；同一回合先写复述，再请用户确认；禁止只发确认表单、不写复述；上一回合漏了复述时，下一回合先补复述再请确认。
- 更新 README、help、NOTICE，重装技能，提交并推送。

先问：

- 规格批准前不改技能正文。
- 运行 `retro` 时若要改业务仓库的产品代码，停下来走现有生命周期，不在 `retro` 里直接改。

禁止做：

- 不新增 `ce-brainstorm`、`lfg`、`ce-noslop`、`ce-plan`、`ce-work` 这类与原生技能重复的入口。
- 不把每次对话都写成一条 learning。
- 不把 Compound Engineering 的技能原文拷进本仓库。
- 不强制推送。

## 成功标准

1. `skills/` 下有 `compound` 和 `retro`，`name` 与目录名一致，正文为中文。
2. 技能总数为 58。没有新增其他技能目录。
3. `using-agent-toolbox` 的决策树或收尾步骤能指向 `compound` 和 `retro`，并写明何时自动评估。
4. `compound` 写明够格门槛、一次一条、最便宜落点，以及不够格时不写。
5. `retro` 写明默认当前对话、指定范围才读历史会话、成本和当前树检查、自动改环境、产品代码转走。
6. `clarify-then-build` 和 `references/rounds.md` 都写明：先在回复正文复述，再请确认；漏了复述就先补再问。
7. README、help、NOTICE 与上述行为一致。NOTICE 提到 Compound Engineering，并写明没有收录原文。
8. `~/.agents/skills/` 中对应技能与仓库哈希一致。
9. 变更已提交并推送到 `origin/main`。

## 这次不做的事

- 不安装 Compound Engineering 插件。
- 不实现跨宿主的完整会话挖掘器，也不做 Compound Packs、`lfg` 自动开 PR。
- 不改 humanizer 全局规则正文，除非闭环触发必须有一句入口说明；入口说明放在 `using-agent-toolbox`。
- 不把这次规格写进各业务仓库。

## 仍待回答的问题

无。范围已在访谈中确认。复述确认的技能修补按用户这次补充纳入本规格。
