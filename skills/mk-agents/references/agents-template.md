# AGENTS.md template (adapt, do not fill blindly)

The output `AGENTS.md` should be concise, repository-specific, and written in English unless requested otherwise. Only include substantiated commands and paths.

```markdown
# Project Agent Guide

## Project Overview
- Purpose: [confirmed project goal and core concepts]
- Stack: [verified technologies and versions where available]

## Repository Map
- `[stable/source-or-config/path]`: [responsibility] (exclude volatile paths/filenames of specs, designs, QA, issues, audits, or other generated artifacts)

## Setup and Commands
- Install: `[command from project evidence]`
- Develop: `[command from project evidence]`
- Build: `[command from project evidence]`
- Lint/typecheck: `[command from project evidence]`
- Test: `[command from project evidence]`

## Implementation Conventions
- [observed naming/style patterns and architecture boundaries]
- [how to work with existing modules, types, errors and tests]

## Working with Requirements
- Clarify behavior-affecting ambiguities before implementing; do not silently invent product requirements or override existing decisions.
- Report discrepancies between requirements, design, and code rather than guessing.

## Validation and Completion
- [checks relevant to the changed area]
- State which checks actually ran, which did not, and why.

## Safety and Scope
- [files or operations requiring extra care]
- Avoid unrelated refactors and do not expose secrets.
```

## Selection guidelines
- Include project-specific commands and paths, not placeholders. If a command is unknown, omit it and mention the gap in the user-facing summary.
- Add framework-specific rules only when supported by repository evidence or user choices.
- Add testing, database, UI/accessibility, security, performance, deployment, or generated-code sections only when relevant.
- Distinguish `AGENTS.md` (project overview, core concepts, and agent operating rules) from `README.md` (human onboarding) and specification/design documents; never duplicate them or list volatile paths/filenames to generated artifacts in `AGENTS.md`.
- For an existing `AGENTS.md`, prefer surgical updates over replacement.

## Example question set (to be asked in Japanese)
1. Which package manager should be standard? A: Follow the repository lockfile (recommended) / B: Specify another.
2. May the agent execute database migrations? A: Prepare migrations but require human approval to execute (recommended) / B: Permit execution in development only.
3. If tests do not yet exist, what should the agent do? A: Add focused tests when making changes (recommended) / B: Propose a test strategy first.

When the user delegates a decision, including through Japanese expressions meaning "decide for me" or "leave it to you", choose defaults only within the delegated scope and explain the rationale in Japanese.
