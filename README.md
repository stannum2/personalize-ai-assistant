# Letstalk Master

> Privacy-first assistant configuration, packaged as a reusable Codex skill.

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?style=for-the-badge&logo=openai&logoColor=white)](./SKILL.md)
[![AI Personalization](https://img.shields.io/badge/AI-Personalization-7c3aed?style=for-the-badge)](#what-it-does)
[![Privacy First](https://img.shields.io/badge/Privacy-First-059669?style=for-the-badge)](#privacy-first)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](./LICENSE)

**Letstalk Master** is a Codex skill for people who use AI assistants every day and want those assistants to follow clear, durable preferences across tools and projects. The installable skill name remains `personalize-ai-assistant`, while the project brand is **Letstalk Master**.

Instead of manually rewriting `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or other assistant instructions from scratch, this skill helps an agent locate config surfaces, collect approved evidence, and safely package long-term preferences into the right configuration layer.

## Why This Exists

Most AI assistants are powerful but forgetful across tools and projects:

| Without personalization | With this skill |
|---|---|
| You repeat the same preferences across tasks. | Stable preferences become durable config. |
| Project-specific rules leak into global memory. | Rules are scoped to user, project, or skill layers. |
| Assistants overfit to one-off requests. | Preferences are scored by evidence and confidence. |
| Config files grow messy and hard to audit. | Changes are small, explicit, and reversible. |

## What It Does

This skill guides an AI assistant through a structured personalization workflow:

1. **Detect personalization surfaces**  
   Find candidate config files such as `~/.codex/AGENTS.md`, project-level `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `GEMINI.md`, and skill directories.

2. **Collect approved evidence**  
   Use explicit preference lists, user-provided examples, project conventions, and existing rules to identify stable preferences.

3. **Build an evidence ledger**  
   Record candidate rules, evidence, confidence, destination config, and risk before editing anything persistent.

4. **Choose the right packaging layer**  
   Decide whether a preference belongs in global config, project instructions, a reference file, or a reusable custom skill.

5. **Patch safely and verify**  
   Apply small, reviewable edits; preserve existing rules; re-read final files; and report what changed.

## Designed For

- Codex users who maintain `AGENTS.md` or reusable skills.
- Claude Code users who rely on `CLAUDE.md`/memory-style instructions.
- Cursor or Gemini CLI users who want project-level assistant rules.
- Researchers, engineers, and builders who repeatedly ask AI assistants to follow specific workflows.
- Teams exploring how to make AI assistants more personal without turning memory into a black box.

## Quick Start

Clone the repository into your Codex skills directory:

```bash
git clone https://github.com/stannum2/letstalk-master.git ~/.codex/skills/personalize-ai-assistant
```

Then invoke it in Codex:

```text
$personalize-ai-assistant Review the preferences I provide and update my assistant config safely.
```

Or use it for a project-specific setup:

```text
$personalize-ai-assistant Create a project-level AGENTS.md from this repository's existing instructions.
```

## Example Prompts

```text
Use $personalize-ai-assistant to improve ~/.codex/AGENTS.md from this preference list.
```

```text
Use $personalize-ai-assistant to package this repeated code-review checklist into a reusable custom skill.
```

```text
Use $personalize-ai-assistant to translate my Codex preferences into Claude Code and Cursor-friendly instruction files.
```

## Privacy First

This skill is intentionally conservative about private data.

- It works from **explicit user-provided rules, sample prompts, approved files, and existing config files**.
- It does **not** inspect shell data, email, browser data, credential files, or unrelated personal files.
- It separates durable preferences from one-off task constraints.
- It avoids persisting secrets, private identities, or unnecessary personal data.
- It asks the assistant to explain which approved evidence supported each new rule.

The bundled detection script reports candidate paths and file metadata. It does not dump sensitive file contents.

## Repository Structure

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

## Detection Script

Run the local context detector:

```bash
python3 scripts/detect_personalization_context.py --project .
```

It returns a JSON map of likely personalization surfaces, for example:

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

## A Good Personalization Rule

Good assistant personalization is concrete and scoped:

```markdown
- When editing a repository, inspect existing project conventions and run the narrowest relevant validation before reporting completion.
```

Bad personalization is vague or flattering:

```markdown
- Understand me deeply and always be helpful.
```

## Star And Watch

If this skill helps you make AI assistants feel less generic and more like your own working environment, please **star** the repository and **watch** future updates.

Ideas, issues, and pull requests are welcome.

## License

MIT License. See [LICENSE](./LICENSE).
