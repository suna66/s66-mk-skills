# s66-mk-skills

**11 Agent Skills and reusable coding rules** for AI-assisted software development, from exploring an idea to implementing, testing, and maintaining it.

The skills follow the [Agent Skills specification](https://agentskills.io/) and can be used with **GitHub Copilot**, **Antigravity**, and **Claude Code**. Skills define workflows; rules define coding conventions and constraints. You can adopt either independently.

**How-to guides:** [English](docs/howto.md) · [日本語](docs/howto.ja.md)

## Quick start

1. Clone this repository: `git clone https://github.com/suna66/s66-mk-skills.git`
2. Copy a complete skill folder, such as `skills/mk-spec/`, into the appropriate directory in the [setup table](#install-skills).
3. Open your target project in your agent and try: **"Use `mk-spec` to organize these requirements and tell me what still blocks design."**

For an existing project, start with `mk-agents` to document project conventions. For a larger feature, use `mk-spec` → `mk-design` → `mk-qa` → `mk-implement`. If you are unsure what to do next, ask `mk-master` to suggest a priority and the appropriate skill.

## Install skills

Copy each selected skill folder directly into a skills directory below. Keep `SKILL.md` together with any bundled `references/`, `assets/`, and `scripts/`; installing only the raw `SKILL.md` omits those files.

| Agent | Project | Personal |
| --- | --- | --- |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` (Copilot CLI) |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | `.agents/skills/` (`.agent/skills/` also supported) | `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

For example, from the **target project root**, set the source to your clone and choose a destination from the table:

```sh
mkdir -p .github/skills
cp -R /path/to/s66-mk-skills/skills/mk-spec .github/skills/
```

```powershell
New-Item -ItemType Directory -Force -Path '.github\skills' | Out-Null
Copy-Item -Recurse -LiteralPath 'C:\path\to\s66-mk-skills\skills\mk-spec' -Destination '.github\skills'
```

After installation, your project should contain `.github/skills/mk-spec/SKILL.md` (or the equivalent path for your agent). In Copilot CLI, `/skills` lists the skills that are available.

Copilot CLI can also register the full collection without copying it: `copilot skill add /path/to/s66-mk-skills/skills`. This registers the directory in your CLI settings; it does not copy skills into a target project.

## Choose a skill

Paths below are relative to the **project where the skill is used**, not this repository.

| Skill | Use it to… | Main output |
| --- | --- | --- |
| [`mk-idea`](skills/mk-idea/SKILL.md) | Explore an idea, compare options, and hand promising ideas to `mk-spec` | `ideas/<slug>/` |
| [`mk-spec`](skills/mk-spec/SKILL.md) | Define requirements and acceptance criteria and assess design readiness | `docs/spec/<feature-name>.md` |
| [`mk-design`](skills/mk-design/SKILL.md) | Create or update designs, diagrams, ADRs, and `CHG-*` history | `docs/design/` |
| [`mk-qa`](skills/mk-qa/SKILL.md) | Design test cases, requirement coverage, and regression checks without executing tests or writing test code | `docs/qa/` |
| [`mk-implement`](skills/mk-implement/SKILL.md) | Implement features, design changes, and fixes; write and run tests | Project code and tests |
| [`mk-fix`](skills/mk-fix/SKILL.md) | Investigate a bug and propose a fix plan before requesting explicit approval to execute it | `docs/issues/<id>/` |
| [`mk-master`](skills/mk-master/SKILL.md) | Prioritize tasks, track dependencies, and save session handoffs | `tasks/` by default; `issues/` if selected or already established |
| [`mk-agents`](skills/mk-agents/SKILL.md) | Document project-specific conventions and commands for coding agents | `AGENTS.md` |
| [`mk-project-audit`](skills/mk-project-audit/SKILL.md) | Review repository structure, Git hygiene, CI, and secrets in current files | `docs/audit/project-audit.md` |
| [`mk-dependency-audit`](skills/mk-dependency-audit/SKILL.md) | Review dependency vulnerabilities, licenses, and upgrade options | `docs/audit/dependency-audit.md` |
| [`mk-security-review`](skills/mk-security-review/SKILL.md) | Review IaC, web APIs, and mobile apps locally and model threats | `docs/security/` |

For exact modes and approval requirements, see each `SKILL.md`. For example, `mk-dependency-audit` requires prior approval for all external communication, `mk-security-review` does not access live cloud environments or deploy, and `mk-implement` does not commit or push without explicit authorization.

## Use the coding rules

The files under `rules/` are **source files**, not agent-ready configuration. Select or adapt the rules that match your project:

- [Core rules](rules/core): [architecture](rules/core/architecture.md), [testing](rules/core/testing.md), [security](rules/core/security-general.md), [change management](rules/core/change-management.md), and [AI agent guidance](rules/core/ai-agent-general.md).
- [Language rules](rules/language): [Bash](rules/language/bash.md), [Go](rules/language/go.md), [Python](rules/language/python.md), [Rust](rules/language/rust.md), and [TypeScript](rules/language/typescript.md).

[`rule-gen`](tools/rule-gen/README.md) converts the source rules for Copilot and Antigravity. With Python 3.11+ and `uv`, run this from the **cloned `s66-mk-skills` repository**:

```sh
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py --output "../my-project" --dry-run
```

Replace `../my-project` with the path to your target repository. Review the preview, then remove `--dry-run` to write the files. The generator refuses to overwrite manually maintained files at the same paths.

| Target | Generator output |
| --- | --- |
| GitHub Copilot | `.github/copilot-instructions.md` and `.github/instructions/*.instructions.md` |
| Antigravity | `.agent/rules/*.md` (legacy workspace path) |
| Claude Code | Not generated. Adapt selected rule bodies to [`CLAUDE.md` or `.claude/rules/`](https://code.claude.com/docs/en/memory) using Claude Code's own format. |

Check that your agent version recognizes the generated files before relying on them. In particular, the generator puts a comment before the YAML frontmatter, while [Antigravity's rule format](https://antigravity.google/docs/rules/) requires frontmatter at the start of each rule. If a generated rule is not loaded, use the documented format for a separate, manually maintained rule. Local files excluded from Git are not available to agents working only from the remote repository.

## Repository map

- [`skills/`](skills): installable skill bundles.
- [`rules/`](rules): source Markdown rules.
- [`tools/rule-gen/`](tools/rule-gen): rule generator and usage notes.
- [`docs/specs/`](docs/specs): specifications for the skills in this repository. This is separate from `docs/spec/`, where `mk-spec` writes requirements in a target project by default.

## License

[MIT](LICENSE)
