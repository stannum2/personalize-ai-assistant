# Letstalk Master

> 一个隐私优先的 Codex Skill，用来把你明确提供的偏好整理成可复用、可审计的 AI 助手配置。

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?style=for-the-badge&logo=openai&logoColor=white)](./SKILL.md)
[![AI Personalization](https://img.shields.io/badge/AI-Personalization-7c3aed?style=for-the-badge)](#它解决什么问题)
[![Privacy First](https://img.shields.io/badge/Privacy-First-059669?style=for-the-badge)](#隐私优先)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](./LICENSE)

**Letstalk Master** 是一个面向 Codex、Claude Code、Cursor、Gemini CLI 等 AI 助手的个性化配置 Skill。它的安装名保持为 `personalize-ai-assistant`，项目品牌名为 **Letstalk Master**。

它不是黑箱记忆，也不是自动读取个人数据。它只处理用户明确提供的偏好、示例、配置文件和项目规则，并把这些内容整理成清晰、可修改、可删除的助手说明。

## 它解决什么问题

很多 AI 助手很强，但每次换工具、换项目、换任务时，都需要重新告诉它该如何配合你。

| 常见问题 | Letstalk Master 的做法 |
|---|---|
| 每次都要重复说明偏好。 | 把稳定偏好整理成持久配置。 |
| 项目规则和全局规则混在一起。 | 区分用户级、项目级和 Skill 级配置。 |
| 单次任务要求被错误当成长久规则。 | 用证据、范围和风险来判断是否持久化。 |
| 配置文件越写越乱。 | 小步修改、保留原规则、方便回看和撤销。 |

## 它会做什么

这个 Skill 会引导 AI 助手完成一套保守、透明的配置流程：

1. **定位配置入口**
   找到可能需要调整的配置位置，例如 `~/.codex/AGENTS.md`、项目级 `AGENTS.md`、`CLAUDE.md`、`.cursorrules`、`GEMINI.md` 或 Skill 目录。

2. **收集已批准的信息**
   只使用用户明确提供的偏好清单、示例文本、当前项目规则和已有配置文件。

3. **生成证据清单**
   在修改持久配置前，记录候选规则、依据、置信度、目标文件和潜在风险。

4. **选择合适的沉淀方式**
   判断一条规则应该进入全局配置、项目说明、参考文档，还是单独封装成可复用 Skill。

5. **安全修改并验证**
   小范围 patch，保留已有规则，修改后重新读取文件，并报告具体变更。

## 适合谁使用

- 经常使用 Codex，并维护 `AGENTS.md` 或自定义 Skill 的用户。
- 使用 Claude Code，希望整理 `CLAUDE.md` 或类似记忆文件的用户。
- 使用 Cursor / Gemini CLI，希望统一项目级助手规则的用户。
- 想让多个 AI 助手遵守同一套工作偏好的人。
- 希望个性化可控、透明、可撤销，而不是依赖黑箱记忆的人。

## 快速开始

把仓库安装到 Codex skills 目录：

```bash
git clone https://github.com/stannum2/letstalk-master.git ~/.codex/skills/personalize-ai-assistant
```

然后在 Codex 中调用：

```text
$personalize-ai-assistant 根据我提供的偏好清单，安全更新我的助手配置。
```

也可以用于项目级配置：

```text
$personalize-ai-assistant 根据这个仓库已有的说明文件，生成一份项目级 AGENTS.md。
```

## 示例用法

```text
Use $personalize-ai-assistant to improve ~/.codex/AGENTS.md from this preference list.
```

```text
Use $personalize-ai-assistant to package this repeated code-review checklist into a reusable custom skill.
```

```text
Use $personalize-ai-assistant to translate my Codex preferences into Claude Code and Cursor-friendly instruction files.
```

## 隐私优先

Letstalk Master 的默认边界非常保守：

- 只处理**用户明确提供的规则、示例、已批准文件和已有配置**。
- 不检查邮箱、浏览器数据、凭据文件、终端记录或无关个人文件。
- 不把临时任务要求自动变成长久规则。
- 不写入密钥、身份信息或不必要的个人数据。
- 每条新增规则都应能说明来源、范围和修改理由。

检测脚本只报告候选路径和文件元数据，不导出文件正文。

## 仓库结构

```text
letstalk-master/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── config-targets.md
│   └── personalization-model.md
└── scripts/
    └── detect_personalization_context.py
```

## 本地检测脚本

运行：

```bash
python3 scripts/detect_personalization_context.py --project .
```

输出是一份 JSON 地图，用来展示可能的配置入口，例如：

```json
{
  "existing_targets": 7,
  "targets": [
    {
      "path": "/Users/example/.codex/AGENTS.md",
      "assistant": "codex",
      "scope": "user",
      "kind": "instruction_file",
      "exists": true
    }
  ]
}
```

## 什么是好的个性化规则

好的规则应该具体、可执行、有范围：

```markdown
- 修改代码前，先查看项目现有约定，并在完成后运行最相关的验证命令。
```

不好的规则通常过于模糊：

```markdown
- 深入理解用户，永远给出最好的帮助。
```

## Star And Watch

如果你也希望 AI 助手更像一个可配置的工作伙伴，而不是每次都从零开始，请给这个仓库一个 **Star**，也欢迎 **Watch** 后续更新。

欢迎提交 issue、建议和 pull request。

## License

MIT License. See [LICENSE](./LICENSE).
