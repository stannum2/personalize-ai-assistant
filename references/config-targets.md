# Configuration Targets

## Principle

Discover before editing. AI assistant configuration paths vary by product version, project layout, and user setup. Prefer existing local files over assumed defaults, and ask before creating product-specific files outside the current assistant's ecosystem.

## Common Targets

| Target | Scope | Use For | Editing Guidance |
|---|---|---|---|
| `~/.codex/AGENTS.md` | Codex user | Global collaboration and workflow preferences | Best default for broad Codex behavior. Keep concise and durable. |
| `<repo>/AGENTS.md` | Codex project | Repository-specific build/test/style/domain rules | Use when rules should not leak to other projects. |
| `~/.codex/config.toml` | Codex runtime | Model/provider/features/trusted project settings | Do not edit for communication preferences unless explicitly requested. |
| `CLAUDE.md` | Claude Code memory/instructions | Project or user instructions for Claude-style assistants | Inspect existing hierarchy before creating; avoid duplicating Codex-only rules blindly. |
| `.cursorrules` or `.cursor/rules/` | Cursor project | Editor/project coding guidance | Use for codebase-specific behavior, not broad life/work preferences. |
| `GEMINI.md` | Gemini CLI/project | Assistant guidance in Gemini-style setups | Create only when the user uses that assistant or asks for cross-assistant packaging. |
| Custom skill folder | Assistant skill ecosystem | Repeated specialized workflow with references/scripts/assets | Use when config rules alone would become long or procedural. |

## Safe Editing Order

1. Read existing target file and nearby project instructions.
2. Identify whether the file already has a personalization section.
3. Patch only the relevant section; preserve unrelated rules.
4. Keep rules assistant-agnostic when packaging across multiple tools.
5. Re-read the final file and report exactly what changed.

## Cross-Assistant Portability

When translating preferences across Codex, Claude Code, Cursor, Gemini, or similar tools:

- Keep universal behavior rules in plain Markdown bullets.
- Avoid tool names in the rule unless the behavior is tool-specific.
- Separate collaboration style from runtime configuration.
- Put volatile implementation details in references or project files, not global memory.
- Never assume one assistant's sandbox, approval, or plugin model applies to another.

## Suggested Section Template

```markdown
## Personalized Collaboration Rules

- Default to Chinese for ordinary conversation and status updates; use English for English deliverables.
- Read provided files/logs/docs before giving conclusions.
- For benchmark metrics, state denominator, pass definition, exclusions, and no-valid-result handling.
- Preserve originals and create edited copies for documents, PPTs, and generated reports unless asked otherwise.
```

## Risk Checks

- **Overfitting**: A rule based on one task may harm future tasks.
- **Privacy**: History-derived rules can accidentally reveal sensitive content.
- **Scope leak**: Project-specific rules in global config can create wrong defaults elsewhere.
- **Config conflict**: New rules may contradict existing assistant or project instructions.
- **Staleness**: Product-specific config paths and behavior may change; prefer local discovery.
