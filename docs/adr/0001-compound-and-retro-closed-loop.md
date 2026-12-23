# 用 compound 和 retro 收成闭环

工具箱原先按生命周期推进，结束时没有固定动作把教训留给下次。Compound Engineering 的 compound 和 retro 能补上这一段，但它的访谈、文风、调试和审查与本仓库已有技能重复。决定只新增 `compound` 和 `retro` 两个技能，其余继续用原生技能。教训先写入测试、lint、`CONSTRAINTS.md`、ADR、`GLOSSARY.md` 或指令文件，这些落点接不住时再写 `docs/solutions/` 里的 learning。完成需求、修完 bug、改完代码后自动评估，够格才写；`compound` 和 `retro` 都自动写入。`retro` 默认回顾当前对话，用户指定范围时再读本机上这个仓库相关的历史会话。

考虑过的做法：把 compound 和 retro 写进现有入口和文档技能、不新增技能；以及整套搬入 Compound Engineering。前者会让入口技能同时承担分流和沉淀，后者会和原生技能抢入口。
