# Personalization Model

## Purpose

Use this reference when converting user history into persistent assistant behavior. The output should be grounded, reversible, and useful across future tasks.

## Signal Types

| Signal | Strength | Examples | Notes |
|---|---:|---|---|
| Direct instruction | Very high | "默认中文", "直接改文件", "不要只给建议" | Preserve unless unsafe or contradicted later. |
| Repeated correction | High | User repeatedly changes metric denominators or task definitions | Encode the underlying preference, not only the exact correction. |
| Repeated workflow | High | Always asks for CSV/Markdown reports after log analysis | Convert into a default workflow rule. |
| Artifact pattern | Medium | Frequent PPT notes, Lark docs, benchmark summaries | Useful for choosing tools and output shapes. |
| Tone/style preference | Medium | Prefers concise academic rewrites, concrete numbers | Keep rules actionable and not personality-heavy. |
| Single event | Low | One isolated request | Do not persist unless the user explicitly says it is a long-term preference. |

## Confidence Labels

- **Must**: Explicit user instruction or safety-critical constraint.
- **High**: Repeated across at least three tasks or corrected by the user more than once.
- **Medium**: Repeated twice or strongly implied by a cluster of related artifacts.
- **Low**: Plausible but based on a single task; report as observation, do not persist by default.

## Evidence Ledger Format

Use a compact table before editing persistent config:

| Candidate rule | Evidence | Confidence | Destination | Risk |
|---|---|---|---|---|
| Default to Chinese for status and final summaries | Many user tasks and follow-ups in Chinese | High | Global AGENTS.md | Low |
| Always create CSV for every analysis | Some log-analysis tasks requested CSV | Medium | Project or task-specific rule | Could overproduce artifacts |

## Rule-Writing Template

Good persistent rules are imperative, observable, and scoped:

```markdown
- When analyzing benchmark logs, state the denominator, pass definition, excluded cases, and no-valid-result handling before giving the final metric.
```

Avoid rules that are vague, flattering, or hard to verify:

```markdown
- Understand the user deeply and be very helpful.
```

## What To Persist

- Communication defaults: language, brevity, update cadence, directness.
- Workflow defaults: read files first, create derived reports, preserve originals, verify artifacts.
- Domain defaults: common research area, benchmark style, preferred tools.
- Quality gates: citations, validation, metric口径, package integrity, visual checks.
- Negative preferences: words, formats, or behaviors the user explicitly rejects.

## What Not To Persist

- Secrets, tokens, credentials, internal URLs beyond what is necessary for a local config path.
- Sensitive personal data or private third-party information.
- Temporary project constraints that will mislead future tasks.
- Speculation about personality, motives, or identity not needed for assistant behavior.
- Rules that conflict with higher-priority system, developer, security, or tool instructions.

## Packaging Patterns

- **Global config rule**: stable assistant-wide behavior.
- **Project config rule**: repo-specific build, test, writing, or benchmark conventions.
- **Skill reference**: detailed but conditional knowledge that should not live in the main instruction file.
- **Skill script**: repeated deterministic inspection, conversion, or report generation.
- **No edit**: useful observation with weak confidence.
