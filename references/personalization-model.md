# Personalization Model

## Purpose

Use this reference when converting explicit user preferences and approved local artifacts into persistent assistant behavior. The output should be grounded, reversible, and useful across future tasks.

## Signal Types

| Signal | Strength | Examples | Notes |
|---|---:|---|---|
| Direct instruction | Very high | "Ask before destructive changes" or "Keep final summaries concise" | Preserve unless unsafe or contradicted later. |
| User-provided example | High | A pasted before/after answer showing the desired structure | Encode the underlying preference, not only surface wording. |
| Approved workflow | High | A checklist the user explicitly asks to reuse | Convert into a scoped default workflow rule. |
| Existing config | Medium | A project `AGENTS.md` defines build and test commands | Preserve local conventions and avoid duplication. |
| Style preference | Medium | A requested tone, format, or level of detail | Keep rules actionable and not personality-heavy. |
| Single event | Low | One isolated request | Do not persist unless the user explicitly says it is a long-term preference. |

## Confidence Labels

- **Must**: Explicit user instruction or safety-critical constraint.
- **High**: Explicitly marked reusable by the user or strongly supported by approved artifacts.
- **Medium**: Supported by an existing config file or a small set of related approved examples.
- **Low**: Plausible but based on a single task; report as observation, do not persist by default.

## Evidence Ledger Format

Use a compact table before editing persistent config:

| Candidate rule | Evidence | Confidence | Destination | Risk |
|---|---|---|---|---|
| Ask before destructive repository operations | User supplied as a standing preference | Must | Global AGENTS.md | Low |
| Create a reusable release checklist skill | User provided a checklist and asked to package it | High | Custom skill | Could become too broad |

## Rule-Writing Template

Good persistent rules are imperative, observable, and scoped:

```markdown
- When editing code, inspect existing project conventions before adding new patterns.
```

Avoid rules that are vague, flattering, or hard to verify:

```markdown
- Understand the user deeply and be very helpful.
```

## What To Persist

- Communication defaults: language, brevity, update cadence, directness.
- Workflow defaults: inspect approved files first, preserve originals, verify artifacts, ask before broad rewrites.
- Tool defaults: preferred local commands, config locations, or validation steps.
- Quality gates: citations, validation, package integrity, visual checks, review criteria.
- Negative preferences: words, formats, or behaviors the user explicitly rejects.

## What Not To Persist

- Secrets, tokens, credentials, internal URLs beyond what is necessary for a local config path.
- Sensitive personal data or private third-party information.
- Temporary project constraints that will mislead future tasks.
- Speculation about personality, motives, or identity not needed for assistant behavior.
- Rules that conflict with higher-priority system, developer, security, or tool instructions.

## Packaging Patterns

- **Global config rule**: stable assistant-wide behavior.
- **Project config rule**: repo-specific build, test, writing, or review conventions.
- **Skill reference**: detailed but conditional knowledge that should not live in the main instruction file.
- **Skill script**: repeated deterministic inspection, conversion, or report generation.
- **No edit**: useful observation with weak confidence.
