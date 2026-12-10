# How-To Guide: Getting the Most Out of `s66-mk-skills`

[日本語版](./howto.ja.md)

This guide covers all **12 skills** in `s66-mk-skills`, how they work together across the development lifecycle, practical recipes, and usage tips. Refer to each skill's `SKILL.md` for authoritative behavior, output paths, and approval requirements.

---

## 1. Overview: Roles and Relationships of the 12 Skills

Each skill has a distinct responsibility and source of truth. Requirements, design, QA, tasks, and implementation history are maintained separately to avoid duplication and inconsistencies.

- **References from design to specifications** use requirement IDs or identifiable requirement names/headings. Generated design documents must not include specification file paths, URLs, or links. Links between design documents are allowed.
- **References from QA artifacts and bug records to specifications/designs** also use stable IDs or identifiable headings/descriptions rather than file-path links.

```mermaid
flowchart LR
    Idea["mk-idea<br/>(ideas/&lt;slug&gt;/)"] --> Spec["mk-spec<br/>(docs/spec/)"]
    Spec --> Design["mk-design<br/>(docs/design/)"]
    Spec --> QA["mk-qa<br/>(docs/qa/)"]
    Design --> QA
    Design --> Impl["mk-implement<br/>(code, tests, Git)"]
    QA -. "Use TC cases in test implementation" .-> Impl
    Fix["mk-fix<br/>(docs/issues/)"] -. "Route by root cause" .-> Spec
    Fix -.-> Design
    Fix -.-> Impl
    Fix -. "Regression test design" .-> QA
    Reverse["mk-reverse<br/>(docs/reverse/)"] -. "Evidence-backed handoff" .-> Spec
    Reverse -.-> Design
    Reverse -.-> QA
    Reverse -. "Task candidates; register after approval" .-> Master
    Master["mk-master<br/>(tasks/)"] -. "Suggest next work and skills" .-> Spec
    Master -.-> Design
    Master -.-> QA
    Master -.-> Impl
    Master -.-> Fix
    Agents["mk-agents<br/>(AGENTS.md)"] -. "Development conventions" .-> Impl
    Audit["mk-project-audit<br/>mk-dependency-audit<br/>mk-security-review"] -. "Findings (PAUD / DAUD / SEC)" .-> Master
```

### Deliverables and ID Cheat Sheet

| Skill | Responsibility / source of truth | Default output | IDs | Code changes |
|---|---|---|---|---|
| **mk-reverse** | Evidence-backed analysis of existing code, recovered current architecture, handoffs | `docs/reverse/` | `REV-FR-0001`, `REV-DES-0001`, `REV-Q-0001`, `REV-CON-0001` | No; analysis artifacts only |
| **mk-idea** | Brainstorming, exploration, and idea journals | `ideas/<slug>/` | `IDEA-001`, `DEC-001` | No |
| **mk-spec** | Requirements, acceptance criteria, design readiness | `docs/spec/*.md` | `FR-001`, `NFR-001`, `UC-001`, `AC-001`, `Q-001` | No |
| **mk-design** | Design documents, Mermaid/SVG, ADRs, change history | `docs/design/` | `DES-AREA-001`, `CHG-0001`, `ADR-0001` | No |
| **mk-implement** | Implementation, automated tests, verification | Repository code and tests | References `CHG-NNNN`, `DES-*`, `TC-*` | **Yes** |
| **mk-qa** | Test strategy, scenarios, cases, requirements coverage | `docs/qa/` | `SC-AREA-001`, `TC-AREA-001`, `QA-Q001` | No; does not run tests or write test code |
| **mk-fix** | Bug investigation, root cause, approval-gated fix planning | `docs/issues/<id>/` | `BUG-001` or existing ID | No; delegates implementation |
| **mk-master** | Epics, tasks, dependencies, session handoff | Root `tasks/` by default | `EPIC-0001`, `TASK-0001`, `DEC-0001` | No |
| **mk-agents** | Project conventions for AI coding agents | `AGENTS.md` | — | No application code changes |
| **mk-project-audit** | Structure, conventions, `.gitignore`, current-file secret hygiene | `docs/audit/project-audit.md` | `PAUD-001` | Approved `fix` only; secrets-related changes are proposals only |
| **mk-dependency-audit** | Vulnerabilities (OSV/NVD), licenses, dependency updates | `docs/audit/dependency-audit.md` | `DAUD-001` | Approved `fix` only |
| **mk-security-review** | Local IaC, Web API, and mobile security review | `docs/security/`: `security-review.md`, `threat-model.md`, `security-test-plan.md` | `SEC-001`, `ST-001` | Individually approved local `fix` only |

`mk-master` uses root `issues/` when explicitly specified or when it is the existing source of truth. If both `tasks/` and `issues/` exist, or legacy `doc/master/` exists, establish the authoritative location before writing.

---

## 2. Gradual Adoption: You Do Not Need Every Skill Immediately

- **Step 1: Minimal starter set (3 skills)**: `mk-agents` + `mk-spec` + `mk-implement`.
  - Establish repository conventions, clarify requirements, then implement and verify. Add `mk-design` before major new features or structural changes.
- **Step 2: Team / medium-size development (7 skills)**: Above + `mk-design`, `mk-qa`, `mk-fix`, `mk-master`.
  - Track design changes (`CHG-NNNN`), design tests, investigate bugs, and manage the backlog.
- **Step 3: Full adoption (all 12 skills)**: Above + `mk-idea`, `mk-reverse`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`.
  - Cover ideation, inherited-codebase onboarding, and periodic quality, dependency, and security reviews.

If unsure which skill to use, consult `mk-master`; if the goal is clear, invoke the specialist directly. `mk-master` suggests the next work and skills, but automatic execution of other skills must not be assumed.

---

## 3. Practical Recipes by Scenario

### Scenario A: Starting a New Project (0 to 1)

1. **Explore an idea (`mk-idea`)**
   > "Use `mk-idea` to brainstorm a CLI tool for organizing local notes."
   - Refine the direction interactively, then ask for a handoff to `mk-spec`.
2. **Make the specification design-ready (`mk-spec`)**
   > "Use `mk-spec` to develop a specification from `ideas/note-cli/handoff-to-mk-spec.md`."
   - Resolve important questions such as `Q-001 [High]` and aim for **Level 3 (ready for design)**.
3. **Establish agent conventions (`mk-agents`)**
   > "Inspect the repository and use `mk-agents` to create `AGENTS.md`."
4. **Produce the design (`mk-design`)**
   > "Use `mk-design` to design the system based on `docs/spec/`."
   - Review and approve the proposed structure before generating `docs/design/` and initial `CHG-0001` history.
5. **Plan work (`mk-master`) and tests (`mk-qa`)**
   > "Use `mk-master` to propose initial tasks from the specification and design."
   > "Use `mk-qa` to write the test strategy and scenarios under `docs/qa/`."
6. **Implement and verify (`mk-implement`)**
   > "Use `mk-implement` to implement `CHG-0001` following the design and `docs/qa/`."
   - Review build/test results. Explicitly request any Git commit or push operations.

### Scenario B: Adopting the Skills in an Existing Project

1. **Document existing conventions (`mk-agents`)**
   > "Inspect the repository structure, commands, and conventions, then create `AGENTS.md` with `mk-agents`."
2. **Run health checks (three audit skills)**
   - Structure, secrets, Git hygiene: "Run `mk-project-audit`."
   - Dependencies, CVEs, licenses: "Run `mk-dependency-audit`." External requests, including registry or license lookups and OSV/NVD checks, require prior approval. If not approved, use local information and disclose freshness limits.
   - Security and IaC: "Run a local security review with `mk-security-review`."
3. **Convert findings into proposed backlog items (`mk-master`)**
   > "Use `mk-master` to organize task candidates from `PAUD-*`, `DAUD-*`, and `SEC-*` findings in `docs/audit/` and `docs/security/`."
   - Register only approved candidates in `tasks/backlog.md`.

### Scenario B-2: Inheriting a Project with Missing or Unreliable Specs (`mk-reverse`)

When only source code is available, or existing documentation may be outdated, **use `mk-reverse` to establish the current state before making changes or running audits**. It may read existing `docs/wiki/` content but does not delete or overwrite it.

1. **Begin with static analysis**
   > "Run `mk-reverse` in `initial` mode. Analyze this repository incrementally, documenting key features, APIs, database, infrastructure, tests, and integrations with evidence. Explicitly list unexamined areas."
   - Do not change source code or live environments. Builds, tests, and application startup are not executed by default.
   - For large repositories, complete analysis in prioritized feature-sized batches.
2. **Review the evidence**
   - Read `docs/reverse/README.md` for scope and limitations.
   - Review `features.md`, `architecture.md`, and `evidence.md` where relevant; irrelevant pages may be omitted.
   - Review `questions.md` and `conflicts.md` for uncertainties and contradictions.
   - Distinguish `Observed` (code observations), `Documented` (existing documentation), `Inferred` (hypotheses), `Unknown`, and `Conflict`. **Current behavior is not automatically an approved requirement.**
3. **Hand off to specialist skills**
   > "Use `mk-spec` with `docs/reverse/handoff/mk-spec.md` to draft current requirements and questions."
   > "Use `mk-design` with `docs/reverse/handoff/mk-design.md` to document the current design."
   > "Use `mk-qa` with `docs/reverse/handoff/mk-qa.md` to identify test scenarios and gaps."
   > "Review task candidates in `docs/reverse/handoff/mk-master.md`; register only the ones I approve."
   - Handoff files are **draft inputs**. Each specialist owns its formal deliverables. Do not assume skills can automatically invoke one another.
4. **Reanalyze changes later**
   > "Run `mk-reverse` in `update` mode to analyze changes since the last run and record them in `docs/reverse/changes.md`."
   - Preserve existing `REV-*` IDs and human annotations. If ownership of text is unclear, propose a diff instead of overwriting it.
   - Use `full` for a comprehensive reanalysis and `handoff` to rebuild handoff drafts.

**Division of responsibility:** `mk-reverse` establishes **what is implemented**; audit skills investigate **risks and problems**; `mk-spec` and `mk-design` establish **what is formally approved**.

### Scenario C: Feature Additions and Specification Changes

For substantial changes, first ask `mk-master` to identify affected areas, documents, tests, and tasks.

1. **Update requirements (`mk-spec`)**
   > "Add passkey login to `docs/spec/auth.md` using `mk-spec` and reassess specification readiness."
2. **Analyze and update the design (`mk-design`)**
   > "Use `mk-design` to assess the specification change and propose design updates."
   - Review impact and approve before recording formal design changes and a new `CHG-NNNN` entry.
3. **Update test design incrementally (`mk-qa`)**
   > "Use `mk-qa` to update test cases and regression impact for `CHG-0002`."
   - Retain existing case IDs where their testing intent is unchanged; record additions, modifications, retirements, and impact.
4. **Implement the change (`mk-implement`)**
   > "Use `mk-implement` to implement `CHG-0002`."
   - When explicitly requesting a commit or push, include the change ID (e.g. `[CHG-0002]`) in the commit message or PR description.
5. **Update task status (`mk-master`)**
   > "Check the completion criteria for `TASK-0012`, mark it `done`, and review dependent tasks."

### Scenario D: Bug Investigation and Fixes

Choose `mk-fix` or direct `mk-implement` according to uncertainty and scope.

**Unknown root cause, possible specification/design impact, or need for an investigation record: `mk-fix`**

1. Investigate: "Use `mk-fix` to investigate token refresh failures during concurrent requests and propose a fix plan."
2. Review `docs/issues/BUG-001/` and its `investigation.md`, `fix-plan.md`, and `verification.md`. Even if the initial request says "fix it," subsequent changes to specifications, designs, QA, or code must wait for explicit approval of the reviewed plan.
3. Approve execution: "Execute the reviewed plan for `BUG-001`. Update requirements/design as needed, have `mk-qa` design reproduction and regression tests before the fix when appropriate, then use `mk-implement` to implement the fix and tests."
4. Record actual verification, unperformed checks, and residual risks in `verification.md` through `mk-fix`. If the environment cannot invoke other skills, pass the handoff information to each skill manually.

**Clear, localized implementation defect with no specification/design change: `mk-implement` directly**

> "Use `mk-implement` to fix this boundary-value bug and add a regression test."

### Scenario E: Daily Work and Session Handoffs

Use `mk-master` as a lightweight coordinator across sessions.

- **Start:** "Use `mk-master` to summarize progress and suggest what to do next."
  - Re-read the authoritative `backlog.md` and propose up to three next tasks based on dependencies and blockers.
- **Finish:** "That's all for today. Use `mk-master` to save the handoff."
  - Save confirmed progress, outstanding issues, and next actions in `current.md`; `backlog.md` remains the source of truth for task states.
- **Pause/resume ideation:** "Save today's brainstorming" → later, "Continue the previous idea using `mk-idea`."

### Scenario F: Periodic Audits and Safe Fixes

The three audit skills (`mk-project-audit`, `mk-dependency-audit`, `mk-security-review`) share these modes:

- **`audit` (default):** Inspect without changing audited targets; create or update reports as needed.
- **`plan`:** Produce prioritized fixes, risks, verification, and rollback plans without applying fixes.
- **`fix`:** Apply minimal changes within explicitly approved scope.
- **`verify`:** Recheck `PAUD-*`, `DAUD-*`, or `SEC-*` findings and report resolved, unresolved, new, or unverified items.

`mk-security-review` also supports **`design`** for specification and architectural threat review. **`cloud` is not supported**. Work, including `fix`, remains local; do not connect to live cloud environments, deploy, or run dynamic tests.

Example:
1. "Run `mk-dependency-audit` in `audit` mode."
2. "Prepare a `plan` for `DAUD-001` and `DAUD-002`."
3. "Apply only the approved patch update for `DAUD-001` in `fix` mode, then `verify`."

### Scenario G: When You Are Not Sure Where to Start

> "Use `mk-master` to review the current status and blockers, then propose the highest-priority work, which skills to use, and the recommended order. Show the plan first."

---

## 4. Choose a Workflow Based on Change Size

| Situation | Recommended workflow |
|---|---|
| Inherit source code with unknown specs/design | `mk-reverse` → review evidence/questions → `mk-spec` / `mk-design` / `mk-qa` → approved tasks in `mk-master` |
| Reanalyze an existing codebase | `mk-reverse update` → review changes/conflicts → update relevant specialist artifacts |
| New feature | `mk-spec` → `mk-design` → `mk-qa` → `mk-implement` |
| Major specification change | `mk-master` impact review → `mk-spec` → `mk-design` → `mk-qa` → `mk-implement` |
| Minor specification change | `mk-spec` → `mk-design` / `mk-qa` if needed → `mk-implement` |
| Minor UI fix / local refactor | `mk-implement`; add other skills if requirements, design, or regression risk is affected |
| Bug with unknown cause | `mk-fix` investigation/plan → approval → relevant spec/design/QA updates → `mk-implement` → `mk-fix` verification record |
| Dependency update | `mk-dependency-audit` impact review → approved fix and verification |
| Security improvement | `mk-security-review` local review → handoff to requirements, design, QA, or implementation as needed |

---

## 5. Six Tips for Effective Use

1. **Use `mk-spec` Level 3 as a design-readiness milestone.** Levels 1–2 can still be useful drafts, but unresolved high-priority `Q-*` items create rework. Aim to resolve them before design.
2. **Respect approval gates and the boundary of "decide for me."** Delegation covers low-risk, reversible decisions. Major `mk-implement` changes, public API or authentication/authorization changes, and potential data loss require review before implementation. Commits and pushes require explicit instructions. Major dependency upgrades need per-package approval; `mk-project-audit` only proposes secrets-related fixes, and directory moves need separate approval.
3. **Keep sources of truth separate.** If implementation reveals a requirement conflict, return it to `mk-spec` rather than silently editing specifications. Keep task states in `backlog.md`, implementation history in Git, and design change handoffs in `docs/design/history/`. Do not recreate an implementation-progress ledger such as `implementation/pending.md` under design documents.
4. **Use stable IDs in prompts, commits, and PRs.** Examples: `FR-001`, `DES-AUTH-001`, `CHG-0002`, `TC-AUTH-001`, `BUG-001`, `TASK-0005`, `PAUD-001`, `DAUD-001`, `SEC-001`, and `REV-FR-0001`. IDs make scope and traceability clearer.
5. **Use bundled validation scripts.** Pass the project root to `mk-design`'s `scripts/validate_design.py` / `scripts/check_traceability.py`, and the authoritative `backlog.md` to `mk-master`'s `scripts/validate_backlog.py` / `scripts/analyze_dependencies.py`. These are structural checks for duplicate IDs, broken local links, and dependency cycles, not proof that requirements or designs are correct.
6. **Separate code observations from approved requirements.** `mk-reverse` findings are not proof of intended behavior. Review `REV-*` evidence, resolve hypotheses and conflicts through `mk-spec` / `mk-design`, protect human-confirmed notes on reanalysis, and disclose unexamined areas.
