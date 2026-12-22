# MK DevTeam

**Your AI-Powered Software Development Team**

**Not just AI coding. A structured AI software development team.**

MK DevTeam is a collection of **16 specialized Agent Skills and reusable coding rules** that bring the roles and workflows of a software development team into your AI coding agent. From exploring ideas and defining requirements to design, implementation, testing, review, verification, and maintenance, each skill has a focused responsibility.

Built with **MK Skills**, following the [Agent Skills specification](https://agentskills.io/). Designed for **GitHub Copilot**, **Antigravity**, and **Claude Code**. Skills define workflows; rules define coding conventions and constraints. You can adopt either independently.

**Repository:** `s66-mk-skills`  
**How-to guides:** [English](docs/howto.md) · [日本語](docs/howto.ja.md)

## Why MK DevTeam?

AI coding agents are powerful, but software development requires more than writing code. MK DevTeam introduces structured engineering workflows into AI-assisted development:

- **Specialized roles:** Each skill focuses on a distinct engineering responsibility.
- **Clear ownership:** `docs/design/` is the single authoritative current-state SSOT for behavior, contracts, acceptance criteria, architecture, data models, and ADRs—emitting `CHG-*` change diffs for downstream implementation and QA. `docs/spec/` is the upstream workspace for refining ideas and change requests to Level 3 before design integration.
- **Controlled changes:** Important modifications and cross-skill handoffs respect explicit approval boundaries.
- **Quality checks:** Reviews identify potential defects, while verification detects gaps and inconsistencies across artifacts.
- **Flexible adoption:** Use a single skill or combine skills into a development workflow.

MK DevTeam is a **skill-based workflow collection**, not a promise of autonomous multi-agent orchestration. You remain in control of decisions and approvals.

## Quick start

1. Clone this repository:

   ```sh
   git clone https://github.com/suna66/s66-mk-skills.git
   ```

2. Copy a complete skill folder, such as `skills/mk-spec/`, into the appropriate directory in the [installation table](#install-skills).
3. Open your target project in your agent and try:

   > Use `mk-spec` to organize these requirements and tell me what still blocks design.

For an existing project, start with `mk-agents` to document project conventions. Scale the workflow to the change size and risk (see [Global Rule 10](docs/artifact-dictionary.md#global-rules)):

- **Small** (localized fix, no design/API/behavior change): `mk-implement` (+ TDD/tests)
- **Medium** (clear feature update or structural change): optional `mk-spec` (when requirements are ambiguous) → `mk-design` (update SSOT + emit `CHG-*`) → `mk-implement` → `mk-review`
- **Large / high-risk** (new feature, ambiguous requirements, architecture, API/DB/auth/security): `mk-spec` (to Level 3) → `mk-design` (integrate into SSOT + emit `CHG-*`) → `mk-qa` → `mk-implement` → `mk-tester` (for running Web/API QA cases) → `mk-review` → `mk-verify`

Use `mk-review` for focused code and design change reviews. Use `mk-verify` to check consistency across requirements, design, implementation, QA, and tasks. These steps are optional when the change does not warrant them.

If you are unsure what to do next, ask `mk-master` to suggest a priority and the appropriate skill. For existing undocumented code, start with `mk-reverse` to gather evidence before formalizing requirements and designs.

## Install skills

To install bundled skills for Copilot and Antigravity in one project, use [`rule-gen --with-skills`](tools/rule-gen/README.md#スキルもコピーする) (all skills), or pass `--skill-groups core,qa` (`core` / `qa` / `audit` / `opt` / `all`) and/or `--skills <name,...>` to copy only what you need. It copies skills to `.github/skills/` and `.agents/skills/` alongside rule generation. For individual skills or Claude Code, use the manual setup below.

Copy each selected skill folder directly into a skills directory below. Keep `SKILL.md` together with any bundled `references/`, `assets/`, and `scripts/`; installing only `SKILL.md` omits supporting files.

| Agent | Project | Personal |
| --- | --- | --- |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` (Copilot CLI) |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | `.agents/skills/` (`.agent/skills/` also supported) | `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

For example, from the **target project root**, set the source to your clone and choose a destination from the table.

**Bash:**

```sh
mkdir -p .github/skills
cp -R /path/to/s66-mk-skills/skills/mk-spec .github/skills/
```

**PowerShell:**

```powershell
New-Item -ItemType Directory -Force -Path '.github\skills' | Out-Null
Copy-Item -Recurse -LiteralPath 'C:\path\to\s66-mk-skills\skills\mk-spec' -Destination '.github\skills'
```

After installation, your project should contain `.github/skills/mk-spec/SKILL.md` (or the equivalent path for your agent). In Copilot CLI, `/skills` lists available skills.

Copilot CLI can also register the full collection without copying it:

```sh
copilot skill add /path/to/s66-mk-skills/skills
```

This registers the directory in your CLI settings; it does not copy skills into a target project.

## Choose a skill

Paths below are relative to the **project where the skill is used**, not this repository.

| Skill | Use it to… | Main output |
| --- | --- | --- |
| [`mk-idea`](skills/mk-idea/SKILL.md) | Explore ideas, compare options, and hand promising ideas to `mk-spec` | `ideas/<slug>/` |
| [`mk-spec`](skills/mk-spec/SKILL.md) | Refine ideas and change requests into Level 3 design-ready requirement inputs for `mk-design` (not read by downstream skills by default once integrated) | `docs/spec/<feature-name>.md` |
| [`mk-design`](skills/mk-design/SKILL.md) | Maintain the single authoritative project SSOT (current behavior, contracts, preserved `FR-*`/`AC-*`, architecture, data models, ADRs) + `CHG-*` diff handoffs for `mk-implement`/`mk-qa`; run standalone technical research (`RES-*`) | `docs/design/` (`research/RES-NNNN.md`) |
| [`mk-qa`](skills/mk-qa/SKILL.md) | Design test cases, requirement coverage, and regression scenarios from authoritative `docs/design/` (+ target `CHG-*`) without executing tests or writing test code | `docs/qa/` |
| [`mk-tester`](skills/mk-tester/SKILL.md) | Execute existing `mk-qa` Web UI and HTTP API test cases without creating persistent test code | `docs/qa/executions/<run-id>/report.md`; local details in `.runner/<run-id>/` |
| [`mk-implement`](skills/mk-implement/SKILL.md) | Implement features, `CHG-*` design changes, and fixes from authoritative `docs/design/`; write and run tests | Project code and tests |
| [`mk-review`](skills/mk-review/SKILL.md) | Review Git diffs, code, and designs for correctness, security, performance, maintainability, and test risks; propose fixes without modifying implementation | Inline by default (opt-in `docs/review/REV-NNN.md`) |
| [`mk-verify`](skills/mk-verify/SKILL.md) | Verify static traceability from authoritative `docs/design/` (`DES-*` / `FR-*` / `AC-*`) to code, QA, and tasks without changing source artifacts | `docs/verify/VER-NNN.md` |
| [`mk-fix`](skills/mk-fix/SKILL.md) | Investigate bugs and propose fix plans before requesting explicit approval to execute them | Inline by default (opt-in `docs/issues/<id>/`) |
| [`mk-master`](skills/mk-master/SKILL.md) | Prioritize tasks, track dependencies, and save session handoffs | `tasks/` by default; `issues/` if selected or already established |
| [`mk-agents`](skills/mk-agents/SKILL.md) | Document project-specific conventions and commands for coding agents, and onboard local `.developer` prefixes when enabled or requested | `AGENTS.md` (and gitignored `.developer` on approval) |
| [`mk-reverse`](skills/mk-reverse/SKILL.md) | Analyze existing code and architecture, record evidence and unknowns, and prepare handoffs for formal documentation | `docs/reverse/` |
| [`mk-project-audit`](skills/mk-project-audit/SKILL.md) | Review repository structure, Git hygiene, CI, and secrets in current files | `docs/audit/project-audit.md` |
| [`mk-dependency-audit`](skills/mk-dependency-audit/SKILL.md) | Review dependency vulnerabilities, licenses, and upgrade options | `docs/audit/dependency-audit.md` |
| [`mk-security-review`](skills/mk-security-review/SKILL.md) | Review IaC, web APIs, and mobile apps locally; model threats | `docs/security/` |
| [`mk-integrate`](skills/mk-integrate/SKILL.md) | Audit project-wide consistency across code, architecture, docs, terminology, and overlapping libraries without editing source artifacts | `docs/integration/` |

### Review vs. verification

- **`mk-review`** examines a bounded code or design change and reports evidence-based findings with severity, location, impact, and suggested remediation. It does not modify implementation; tests are not run by default.
- **`mk-verify`** traces authoritative `docs/design/` (`DES-*` and preserved `FR-*`/`AC-*`) against implementation evidence, QA scenarios, and task records. It produces a traceability matrix and gap report. It does not execute tests or edit authoritative artifacts.
- **`mk-qa`** designs test scenarios and planned coverage, **`mk-tester`** executes existing Web/API cases and shares a summary while keeping details in Git-ignored `.runner/`, and **`mk-implement`** writes and runs persistent automated tests alongside production code.
- Neither `mk-review` nor `mk-verify` automatically applies suggested fixes. Use the appropriate owning skill after approval.

For exact modes and approval requirements, see each `SKILL.md`. For example, `mk-dependency-audit` requires prior approval for external communication, `mk-security-review` does not access live cloud environments or deploy, and `mk-implement` does not commit or push without explicit authorization.

### Multi-developer ID & filename prefix (`.developer`)

To prevent filename and ID collisions across developers and Git branches (such as `CHG-0001`, `REV-001`, `BUG-001`, or `TASK-0001`), enable `.developer` prefix mode:

1. Create `<project-root>/.developer` (e.g., via `mk-agents`) containing `prefix=<PREFIX>` (`2–6` uppercase ASCII letters/digits starting with a letter, such as `prefix=KOU`).
2. Keep `.developer` in `.gitignore` (never commit it) and record only the shared policy—never personal prefix values—in `AGENTS.md`.
3. When `.developer` is present, skills prepend `<PREFIX>` directly before the numeric portion of new sequence filenames and IDs (e.g., `CHG-KOU0001`). `mk-tester` instead uses a UTC timestamp, e.g., `RUN-KOU-20261213054205`. If multi-developer mode is active and `.developer` is missing—or if `.developer` is malformed—skills pause ID allocation, ask the user, and guide setup via `mk-agents`. See [`docs/artifact-dictionary.md`](docs/artifact-dictionary.md) for the full rule.

## Use the coding rules

The files under `rules/` are **source files**, not agent-ready configuration. Select or adapt rules that match your project:

- [Core rules](rules/core/): [architecture](rules/core/architecture.md), [testing](rules/core/testing.md), [security](rules/core/security-general.md), [change management](rules/core/change-management.md), and [AI agent guidance](rules/core/ai-agent-general.md).
- [Language rules](rules/language/): [Bash](rules/language/bash.md), [C](rules/language/c.md), [C++](rules/language/cpp.md), [Go](rules/language/go.md), [Kotlin](rules/language/kotlin.md), [Python](rules/language/python.md), [Rust](rules/language/rust.md), [Swift](rules/language/swift.md), and [TypeScript](rules/language/typescript.md).

[`rule-gen`](tools/rule-gen/README.md) converts source rules for Copilot, Antigravity, and (optionally with `--with-claude`) Claude Code. With Python 3.11+ and `uv`, run this from the **cloned `s66-mk-skills` repository**:

```sh
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py --output "../my-project" --dry-run
```

Replace `../my-project` with your target repository path. Review the preview, then remove `--dry-run` to write files. Existing files at generated target paths are overwritten when content differs (unrelated custom files without the generated marker are preserved, and symlinks are refused).

| Target | Generator output |
| --- | --- |
| GitHub Copilot | `.github/copilot-instructions.md` and `.github/instructions/*.instructions.md` |
| Antigravity | `.agents/rules/*.md` |
| Claude Code | `.claude/rules/*.md` (when `--with-claude` is passed; otherwise adapt selected rule bodies manually to `CLAUDE.md` or [`.claude/rules/`](https://code.claude.com/docs/en/memory)). |

Generated files place YAML frontmatter at line 1 (with the generated-file marker comment immediately after the closing `---`), matching both Antigravity and GitHub Copilot schemas. Local files excluded from Git are not available to agents working only from the remote repository.

## Repository map

- [`skills/`](skills/): Installable skill bundles.
- [`rules/`](rules/): Source Markdown rules.
- [`tools/rule-gen/`](tools/rule-gen/): Rule generator and usage notes.
- [`tools/copy-skills/`](tools/copy-skills/): Copies generated `.github` and `.agents` directories to a target project directory.
- [`tools/sync-artifact-dictionary/`](tools/sync-artifact-dictionary/): Syncs `docs/artifact-dictionary.md` into every skill's `references/artifact-dictionary.md`.
- [`tools/refactor-skill/`](tools/refactor-skill/SKILL.md): Maintainer skill for auditing, modernizing, and safely optimizing Agent Skills (`SKILL.md` and `references/`).
- [`docs/artifact-dictionary.md`](docs/artifact-dictionary.md): Canonical dictionary of output paths, entrypoints, IDs, statuses, and cross-skill reading rules.
- [`docs/specs/`](docs/specs/) (Japanese) and [`docs/specs/en/`](docs/specs/en/) (English): Specifications for the skills in this repository. This is separate from `docs/spec/`, where `mk-spec` writes requirements in a target project by default.
- [`docs/howto.md`](docs/howto.md) and [`docs/howto.ja.md`](docs/howto.ja.md): English and Japanese usage guides.

## License

[MIT](LICENSE)
