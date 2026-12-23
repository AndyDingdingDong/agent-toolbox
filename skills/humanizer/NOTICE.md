# 来源说明

`humanizer` 是 AndyDingdingDong 自己的文风和代码约束。规则是重新写的，用来处理英文、简体中文和代码三个场景。

它参考了下面这些项目的问题意识，没有收录它们的原文规则：

- [blader/humanizer](https://github.com/blader/humanizer)，作者 Siqi Chen，MIT。英文场景参考它“改得像作者本人、同时保住原意”的做法。
- [cursor/plugins 中的 pstack unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md)，作者 Lauren Tan，MIT。英文场景参考它清理套话、空泛结论和聊天腔的做法。
- [LifelongLazyLearner/qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei)，MIT。中文场景参考它先保义、再改顺简体中文的做法。
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)，MIT。代码场景参考它根据 Andrej Karpathy 对常见编码失误的观察整理出的四条原则：编码前思考、简洁优先、精准修改、目标驱动执行。

代码场景的其余规则来自本仓库作者自己的代码风格偏好，包括公开接口的 docstring、中文块注释、单一入参形态，以及 matplotlib 中文绘图设置。

本仓库使用 MIT 许可证。上面这些来源项目各自保留其原有版权和许可证。本仓库与 blader/humanizer 同名，但不是那个项目的副本。
