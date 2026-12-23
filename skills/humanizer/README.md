# humanizer

`humanizer` 处理三个场景：英文、简体中文和代码。日常写作、回复和改代码时，由全局规则直接执行这些约束。用户点名整理某段已有内容时，再运行这个技能。

## 三个场景

| 场景 | 处理什么 | 规则在哪里 |
|---|---|---|
| 英文 | 英文说明、邮件、发布说明和回复 | [references/english.md](./references/english.md) |
| 中文 | 简体中文稿件、通知、复盘和说明 | [references/chinese.md](./references/chinese.md) |
| 代码 | 写代码、改代码、注释、docstring、命名、冗余和中文绘图脚本 | [references/code.md](./references/code.md) |

技能会先判断场景。用户点名了场景，就按点名的来。繁体中文不在处理范围内。

## 共同约束

- 先检查疑似密码、密钥和 token。发现后停手，不继续改。
- 不改数字、引语、条件、否定和作者原来的判断强度。
- 不补原文没有的事实、经历或结论。
- 原文已经合适时，原样返回。
- 不把改写用于规避 AI 检测，也不协助去掉平台要求的 AI 标识。
- 用户只要求整理代码风格时，保持程序行为和对外接口不变。

## 全局规则

日常写作、回复和改代码时，由全局规则直接执行三份场景文档里的约束条目。例子和改稿说明留在技能文档里。用户点名整理某段已有内容时，再运行这个技能。

Agents Window 要让规则对每个项目生效，把下面两份规则正文贴进 Customize 的 User Rules：

```text
rules/humanizer.mdc
rules/humanizer-code.mdc
```

Terminal UI 读取：

```text
~/.grok/AGENTS.md
~/.grok/rules/humanizer.md
~/.grok/rules/humanizer-code.md
```

规则原文在 [rules/](./rules/)。

技能安装到：

```text
~/.agents/skills/humanizer/
```

它只在用户点名整理已有文本或代码时运行。

## 用法

```text
用 humanizer 把下面这段中文改自然些，保留原意和口吻，只给终稿。
```

```text
用 humanizer 改这段英文，只给终稿。
```

```text
用 humanizer 按我的代码风格整理这个文件。保持行为不变。
```

更多说法见 [examples.md](./examples.md)。执行规则以 [SKILL.md](./SKILL.md) 为准。

## 代码风格从哪里来

代码场景目前收录了这些偏好：

- 编码前思考：明确说明假设，呈现权衡。
- 简洁优先：用最少的代码解决问题，不要过度推测。
- 精准修改：只碰必须碰的，只清理自己造成的混乱。
- 目标驱动执行：定义成功标准，循环验证直到达成。
- 公开接口使用 NumPy 风格 docstring，写清功能、入参、返回值和约束。
- 长逻辑段使用中文块注释，说明原因和产出，不复述下一行代码。
- 每个函数只接受一种入参形态，并行序列必须等长同序。
- 命名使用完整单词或中文，去掉无注释缩写、一次性壳变量和未使用参数。
- 绘制中文图时配置 matplotlib 中文字体，并关闭 unicode minus。

如果以后补充新的个人偏好，应直接改 [references/code.md](./references/code.md)，并同步全局规则里的代码部分。

## 许可

本仓库使用 [MIT License](./LICENSE)。
