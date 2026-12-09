# s66-mk-skills

A collection of **Agent Skills** covering the software development lifecycle—ideation, specification authoring, software design, design-driven implementation, QA test design, bug investigation, task management, `AGENTS.md` generation, and project/dependency/security auditing—together with language-specific coding **Rules**.

Designed for AI coding agents that support the [Agent Skills](https://agentskills.io/) specification and Markdown-based rules, including **GitHub Copilot**, **Antigravity**, and **Claude Code**.

> **New to `s66-mk-skills`?** See the How-To Guide for workflows, scenario playbooks, and tips: [English (`docs/howto.md`)](docs/howto.md) | [日本語 (`docs/howto.ja.md`)](docs/howto.ja.md).

---

## Directory Structure

```text
s66-mk-skills/
├── skills/                  # Agent Skills for AI coding agents
│   ├── mk-idea/             # Interactive brainstorming & Markdown idea journals
│   ├── mk-spec/             # Iterative specification authoring & readiness review
│   ├── mk-design/           # Markdown software design, diagrams & change history
│   ├── mk-implement/        # Design-driven implementation, tests & Git safeguards
│   ├── mk-qa/               # QA test plans, scenarios, cases & requirement coverage
│   ├── mk-fix/              # Evidence-based bug investigation & gated fix planning
│   ├── mk-master/           # Lightweight Markdown task/backlog & session handoff
│   ├── mk-agents/           # Project-grounded AGENTS.md creation & refinement
│   ├── mk-project-audit/    # Repository hygiene, conventions & secret audit
│   ├── mk-dependency-audit/ # Dependency vulnerability, license & upgrade audit
│   └── mk-security-review/  # IaC, Web API & mobile application security review
├── rules/                   # Language-specific coding standards
│   ├── typescript.md
│   ├── python.md
│   ├── go.md
│   └── rust.md
└── docs/
    ├── howto.md             # How-To Guide (English)
    ├── howto.ja.md          # How-To Guide (Japanese)
    └── specs/               # Design specifications for each skill
```

---

## Included Skills

| Skill | Description | Default Output | Example Prompts / Triggers |
| :--- | :--- | :--- | :--- |
| **mk-idea** | Explores vague software concepts through interactive brainstorming, evaluates alternatives, persists idea journals, and prepares handoffs to `mk-spec`. | `ideas/<slug>/` | `"Brainstorm app ideas"`, `"アイディア出し"`, `"前回のアイディアの続き"` |
| **mk-spec** | Refines rough ideas or requirements memos into design-ready specifications, clarifies open questions, and evaluates specification readiness (Levels 1–3). | `docs/spec/*.md` | `"Refine this into a design-ready spec"`, `"Evaluate spec readiness"`, `"仕様をまとめて"` |
| **mk-design** | Creates and updates Markdown software designs (L1–L3), Mermaid/SVG diagrams, ADRs, traceability mappings, and `CHG-NNNN` change history from specifications. | `docs/design/` | `"Create a design from specs"`, `"Analyze spec change impact"`, `"設計書を作成して"` |
| **mk-implement** | Implements features, `CHG-ID` design changes, and bug fixes using the host coding agent with tests, verification, and Git safeguards. | Source code & tests | `"Implement CHG-0002"`, `"Implement from docs/design"`, `"設計書に沿って実装して"` |
| **mk-qa** | Designs QA test plans, scenarios, test cases, and requirement coverage matrices from specs and designs (design-only; never executes tests or writes test code). | `docs/qa/` | `"Design QA test cases"`, `"Update test coverage"`, `"テスト設計をして"` |
| **mk-fix** | Investigates bugs and regressions, establishes evidence-based root causes, prepares gated fix plans, and routes work to `mk-spec`/`mk-design`/`mk-implement`/`mk-qa`. | `docs/issues/<id>/` | `"Investigate this bug"`, `"Plan a safe fix"`, `"バグを調査して"` |
| **mk-master** | Manages Epics, Tasks, priorities, dependencies, blockers, decisions, and session handoffs in repository Markdown. | `tasks/` (or `issues/`) | `"What should I work on next?"`, `"Update the backlog"`, `"タスク管理"`, `"進捗を整理して"` |
| **mk-agents** | Inspects the current project structure, tech stack, commands, and conventions to create or refine a concise `AGENTS.md` for AI coding agents. | `AGENTS.md` | `"Create AGENTS.md"`, `"Set up AI coding agent rules"`, `"AGENTS.md を作成して"` |
| **mk-project-audit** | Audits directory structure, coding conventions, `.gitignore`, current-file secrets, and CI configuration. | `docs/audit/project-audit.md` | `"Run a project audit"`, `"Check repository hygiene"`, `"プロジェクト監査をして"` |
| **mk-dependency-audit** | Inspects dependencies across Node.js, Python, Go, Rust, and Docker for CVEs (OSV.dev / NVD), deprecated packages, OSS licenses, and upgrade paths. | `docs/audit/dependency-audit.md` | `"Run a dependency audit"`, `"Check vulnerabilities and OSS licenses"`, `"依存関係の監査をして"` |
| **mk-security-review** | Performs threat modeling and static security reviews for AWS CDK, CloudFormation, Terraform, Azure Bicep/ARM, GCP IaC, Web APIs, and mobile apps (local-only; never accesses live cloud accounts or deploys). | `docs/security/*.md` | `"Run a security review"`, `"Check IaC security"`, `"セキュリティレビューをして"` |

---

## Included Rules

| File | Language | Highlights |
| :--- | :--- | :--- |
| `rules/typescript.md` | TypeScript | Prohibition of `any` (use `unknown`), naming conventions, async/await, recommended ESLint & `tsconfig` settings |
| `rules/python.md` | Python | PEP 8 compliance, type hints, import ordering, exception handling, context managers, `black` / `ruff` / `mypy` |
| `rules/go.md` | Go | `gofmt` compliance, package & naming conventions, error wrapping, `context.Context`, concurrency, table-driven tests |
| `rules/rust.md` | Rust | `rustfmt` & `clippy` compliance, ownership & borrowing, `Result` / `Option`, avoiding `unwrap()`, module visibility |

---

## Setup & Usage

First, clone this repository locally (using `git` or the GitHub CLI `gh`):

```sh
git clone https://github.com/suna66/s66-mk-skills.git
# or using GitHub CLI
gh repo clone suna66/s66-mk-skills
```

Below are instructions for enabling **Skills** and **Rules** in each tool, either per project (Workspace / Project-local) or globally (Personal / User-level).

---

### 1. GitHub Copilot

GitHub Copilot (VS Code, GitHub Copilot CLI, and Copilot Coding Agent) automatically discovers skills and instructions placed in the following locations.

#### Installing Skills via Copilot CLI (`copilot skill add`)

You can use the **GitHub Copilot CLI** (`copilot`) to register or install skills directly without manually copying files:

```sh
# Register the cloned skills/ directory
copilot skill add /path/to/s66-mk-skills/skills

# Install a single skill from GitHub (into ~/.copilot/skills/<name>/SKILL.md)
copilot skill add https://raw.githubusercontent.com/suna66/s66-mk-skills/main/skills/mk-spec/SKILL.md

# Install a single skill into the current project (.github/skills/<name>/SKILL.md)
copilot skill add --project https://raw.githubusercontent.com/suna66/s66-mk-skills/main/skills/mk-spec/SKILL.md
```

> **Note**: The `gh` CLI itself does not have a built-in `gh skill` subcommand—use `copilot skill add` (or `/skills add` inside an interactive Copilot CLI session) for skills, and `gh repo clone` / `gh api` when fetching `rules/*.md`.

#### Manual Skills Location
- **Project-local**: `<project-root>/.github/skills/<skill-name>/`
- **User-level (Copilot CLI, etc.)**: `~/.copilot/skills/<skill-name>/` (`%USERPROFILE%\.copilot\skills\<skill-name>\` on Windows)

```sh
# Example: Copy all skills into a project (macOS / Linux)
mkdir -p .github/skills
cp -r /path/to/s66-mk-skills/skills/* .github/skills/

# Example: Copy all skills for user-wide use (macOS / Linux)
mkdir -p ~/.copilot/skills
cp -r /path/to/s66-mk-skills/skills/* ~/.copilot/skills/
```

```powershell
# Example: Copy all skills for user-wide use (Windows PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.copilot\skills"
Copy-Item -Recurse -Force "C:\path\to\s66-mk-skills\skills\*" "$env:USERPROFILE\.copilot\skills\"
```

#### Rules Location
For GitHub Copilot, place rules under `.github/instructions/*.instructions.md` (or in `.github/copilot-instructions.md` / `AGENTS.md` at the project root). Adding an `applyTo` frontmatter block lets Copilot automatically apply a rule when editing matching files.

```sh
# Example: Copy the TypeScript rules to .github/instructions/
mkdir -p .github/instructions
cp /path/to/s66-mk-skills/rules/typescript.md .github/instructions/typescript.instructions.md

# Or fetch a rule file directly with gh CLI
mkdir -p .github/instructions
gh api repos/suna66/s66-mk-skills/contents/rules/typescript.md -H "Accept: application/vnd.github.raw" > .github/instructions/typescript.instructions.md
```

Example frontmatter to prepend to `.github/instructions/typescript.instructions.md`:

```yaml
---
applyTo: "**/*.{ts,tsx}"
---
```

> **Tip**: In Copilot Chat or Copilot CLI, ask `"Use mk-spec to organize these requirements"` or `"Run a project audit with mk-project-audit"` to trigger the corresponding skill.

---

### 2. Antigravity

For Antigravity, place skills and rules under `.agent/` in your workspace or under `~/.gemini/` for global use.

#### Skills Location
- **Workspace (Project-local)**: `<project-root>/.agent/skills/<skill-name>/`
- **Global (User-level)**: `~/.gemini/antigravity/skills/<skill-name>/`

```sh
# Example: Copy skills into a workspace (macOS / Linux)
mkdir -p .agent/skills
cp -r /path/to/s66-mk-skills/skills/* .agent/skills/

# Example: Copy skills globally (macOS / Linux)
mkdir -p ~/.gemini/antigravity/skills
cp -r /path/to/s66-mk-skills/skills/* ~/.gemini/antigravity/skills/
```

```powershell
# Example: Copy skills globally (Windows PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\antigravity\skills"
Copy-Item -Recurse -Force "C:\path\to\s66-mk-skills\skills\*" "$env:USERPROFILE\.gemini\antigravity\skills\"
```

#### Rules Location
- **Workspace (Project-local)**: `<project-root>/.agent/rules/<rule-name>.md`
- **Global (User-level)**: `~/.gemini/GEMINI.md` (append or merge the relevant rules as needed)

```sh
# Example: Copy language rules into a workspace (macOS / Linux)
mkdir -p .agent/rules
cp /path/to/s66-mk-skills/rules/typescript.md .agent/rules/
cp /path/to/s66-mk-skills/rules/python.md .agent/rules/
```

```powershell
# Example: Copy a language rule into a workspace (Windows PowerShell)
New-Item -ItemType Directory -Force -Path ".agent\rules"
Copy-Item "C:\path\to\s66-mk-skills\rules\typescript.md" ".agent\rules\"
```

---

### 3. Claude Code

For Claude Code, place skills and rules under `.claude/skills/` and `.claude/rules/` (or `CLAUDE.md`).

#### Skills Location
- **Project-local**: `<project-root>/.claude/skills/<skill-name>/`
- **Personal (User-level)**: `~/.claude/skills/<skill-name>/`

```sh
# Example: Copy skills into a project (macOS / Linux)
mkdir -p .claude/skills
cp -r /path/to/s66-mk-skills/skills/* .claude/skills/

# Example: Copy skills for personal use (macOS / Linux)
mkdir -p ~/.claude/skills
cp -r /path/to/s66-mk-skills/skills/* ~/.claude/skills/
```

```powershell
# Example: Copy skills for personal use (Windows PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills"
Copy-Item -Recurse -Force "C:\path\to\s66-mk-skills\skills\*" "$env:USERPROFILE\.claude\skills\"
```

#### Rules Location
- **Project-local**: `<project-root>/.claude/rules/<rule-name>.md`
- **Personal (User-level)**: `~/.claude/rules/<rule-name>.md`

```sh
# Example: Copy language rules into a project (macOS / Linux)
mkdir -p .claude/rules
cp /path/to/s66-mk-skills/rules/go.md .claude/rules/
cp /path/to/s66-mk-skills/rules/rust.md .claude/rules/
```

```powershell
# Example: Copy language rules for personal use (Windows PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\rules"
Copy-Item "C:\path\to\s66-mk-skills\rules\*.md" "$env:USERPROFILE\.claude\rules\"
```

> **Tip**: In Claude Code, invoke a skill explicitly with a slash command such as `/mk-spec`, or describe the task naturally (e.g., `"Run a project audit"`) to let Claude Code load it automatically.

---

## Notes

- If you want multiple projects to stay in sync with the latest Skills and Rules, consider creating symbolic links (`ln -s` on macOS/Linux or `New-Item -ItemType SymbolicLink` in PowerShell) instead of copying files.
- Refer to each skill's `skills/<skill-name>/SKILL.md` for detailed execution policies and output paths (such as `docs/spec/*.md`, `docs/design/`, or `docs/audit/*.md`).



