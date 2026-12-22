# How-To Guide: Getting the Most from `s66-mk-skills`

[日本語版](./howto.ja.md)

This guide explains how the **16 skills** in `s66-mk-skills` fit together, how to apply them throughout the software development lifecycle, practical workflows for common situations, and tips for reliable day-to-day use.

For exact behavior, output paths, modes, and approval requirements, consult each skill's `SKILL.md`.

---

## 1. Overview: Roles and Relationships of the 16 Skills

Each skill has a distinct responsibility and respects the **source of truth** for requirements, designs, QA, tasks, and implementation history. Keeping those artifacts separate helps prevent documentation drift and contradictory changes.

- **References from designs to specifications** use requirement IDs or identifiable requirement names/headings, **not** specification file paths, URLs, or links. Links between design documents are allowed.
- **QA artifacts and bug records** also refer to requirements and designs by stable IDs or identifiable descriptions rather than direct file-path links.
- **Verification and integration audit reports** may cite repository-relative evidence locations. They do not insert cross-links into authoritative specification or design documents.
- **Test design vs. execution vs. automated test code:** `mk-qa` owns test design and planned coverage; `mk-tester` executes existing Web/API cases and records run summaries; `mk-implement` owns persistent automated test code. Never confuse QA design states (`Confirmed`, `Needs clarification`, `Retired`) with execution results (`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, `INCONCLUSIVE`).

```mermaid
flowchart LR
    Idea["mk-idea<br/>(ideas/&lt;slug&gt;/)"] --> Spec["mk-spec<br/>(docs/spec/ req input)"]
    Spec -- "Level 3 integration" --> Design["mk-design<br/>(docs/design/ single SSOT + CHG-*)"]
    Design -- "SSOT + CHG-*" --> QA["mk-qa<br/>(docs/qa/)"]
    Design -- "SSOT + CHG-*" --> Impl["mk-implement<br/>(code, tests, Git)"]
    QA -. "Test cases inform test implementation" .-> Impl
    QA -. "Existing TC- cases" .-> Tester["mk-tester<br/>(docs/qa/executions/)"]
    Impl -. "Running Web/API target" .-> Tester
    Tester -. "Failure candidates" .-> Fix
    Tester -. "Ambiguous/defective cases" .-> QA
    Impl --> Review["mk-review<br/>(inline by default)"]
    Review --> Verify["mk-verify<br/>(docs/verify/)"]
    Design -. "SSOT (DES/FR/AC) evidence" .-> Verify
    QA -. "QA evidence" .-> Verify
    Fix["mk-fix<br/>(docs/issues/)"] -. "Route by root cause" .-> Spec
    Fix -.-> Design
    Fix -.-> Impl
    Fix -. "Regression test design" .-> QA
    Fix -. "Post-fix live re-test" .-> Tester
    Reverse["mk-reverse<br/>(docs/reverse/)"] -. "Evidence-based handoff" .-> Spec
    Reverse -.-> Design
    Reverse -.-> QA
    Reverse -. "Task candidates" .-> Master
    Master["mk-master<br/>(tasks/)"] -. "Suggest next steps" .-> Spec
    Master -.-> Design
    Master -.-> QA
    Master -.-> Impl
    Master -.-> Fix
    Review -. "Remediation candidates" .-> Master
    Verify -. "Gap remediation candidates" .-> Master
    Agents["mk-agents<br/>(AGENTS.md)"] -. "Project conventions" .-> Impl
    Integrate["mk-integrate<br/>(docs/integration/)"] -. "Cross-cutting consistency findings" .-> Master
    Audit["mk-project-audit<br/>mk-dependency-audit<br/>mk-security-review"] -. "PAUD / DAUD / SEC findings" .-> Master
```

### Artifact and ID Cheat Sheet

| Skill | Responsibility / source of truth | Default output | IDs | Changes code? |
| :--- | :--- | :--- | :--- | :--- |
| **mk-reverse** | Incremental evidence-based analysis of existing code and handoffs | `docs/reverse/` | `REV-FR-0001`, `REV-DES-0001`, `REV-Q-0001`, `REV-CON-0001` | No |
| **mk-idea** | Idea exploration and decision journal | `ideas/<slug>/` | `IDEA-001`, `DEC-001` | No |
| **mk-spec** | Upstream requirement & change-request refinement (design-ready input for `mk-design`; skipped by downstream skills by default once integrated) | `docs/spec/<feature-name>.md` | `FR-001`, `NFR-001`, `UC-001`, `AC-001`, `Q-001` | No |
| **mk-design** | **Single authoritative project SSOT** (current behavior, contracts, preserved `FR-*`/`AC-*`, architecture, data models, ADRs) + `CHG-*` diff handoffs, and standalone technical research | `docs/design/` (research: `docs/design/research/RES-NNNN.md`) | `DES-AREA-001`, `CHG-0001`, `ADR-0001`, `RES-0001` (preserves `FR-*`/`AC-*`) | No (optional approved PoC under `research/RES-NNNN/poc/`) |
| **mk-implement** | Feature implementation, `CHG-*` changes, automated tests, and validation from authoritative `docs/design/` | Project code and tests | References `CHG-NNNN`, `DES-*`, `FR-*`/`AC-*`, `TC-*` | **Yes** |
| **mk-qa** | Test strategy, scenarios, cases, and coverage from authoritative `docs/design/` (+ target `CHG-*`) | `docs/qa/` | `SC-AREA-001`, `TC-AREA-001`, `QA-REF-001`, `QA-Q001` | No; no test execution or test code |
| **mk-tester** | Interactive execution of existing `mk-qa` Web UI and HTTP API cases | `docs/qa/executions/<run-id>/report.md`; local details in `.runner/<run-id>/` | `RUN-<PREFIX>-<YYYYMMDDhhmmss>` (UTC) | No; no test-design edits or persistent test code |
| **mk-review** | Evidence-based review of Git diffs, code, and designs | Inline by default (opt-in `docs/review/REV-NNN.md`) | `REV-F001` (finding within a report) | No; report only |
| **mk-verify** | Static traceability from authoritative `docs/design/` (`DES-*` / `FR-*` / `AC-*`) to code, QA, and tasks | `docs/verify/VER-NNN.md` | `V-R001` (trace row), `VER-F001` (finding) | No; report only |
| **mk-fix** | Bug investigation, root cause, approval-gated fix plan | Inline by default (opt-in `docs/issues/<id>/`) | `BUG-001` or existing ID | No; delegates changes |
| **mk-master** | Epics, tasks, dependencies, session handoffs | Root `tasks/` by default | `EPIC-0001`, `TASK-0001`, `DEC-0001` | No |
| **mk-agents** | Project-specific agent conventions and local `.developer` onboarding | `AGENTS.md` (gitignored `.developer` on approval) | N/A | No |
| **mk-project-audit** | Structure, conventions, Git hygiene, current-file secrets | `docs/audit/project-audit.md` | `PAUD-001` | Approved `fix` only; secret fixes proposed only |
| **mk-dependency-audit** | Vulnerabilities (OSV/NVD), licenses, dependency upgrades | `docs/audit/dependency-audit.md` | `DAUD-001` | Approved `fix` only |
| **mk-security-review** | Local IaC, web API, mobile security review | `docs/security/` (`security-review.md`, `threat-model.md`, `security-test-plan.md`) | `SEC-001`, `ST-001` | Individually approved local `fix` only |
| **mk-integrate** | Project-wide consistency audit across code, architecture, docs, terminology, and libraries | `docs/integration/reports/INT-NNN.md`, `docs/integration/findings.md` | `INT-01`–`INT-07` (categories), `INT-F001` (findings) | No; report and findings ledger only |

`mk-review` finding IDs such as `REV-F001` are distinct from `mk-reverse` IDs such as `REV-FR-0001`. An `Aligned (static)` result from `mk-verify` means that available static evidence is consistent; it does **not** prove runtime correctness or successful tests.

`mk-master` uses root `issues/` when explicitly selected or already established as the source of truth. If both `tasks/` and `issues/` exist, or legacy `doc/master/` is present, confirm the authoritative location before writing.

---

## 2. Recommended Incremental Adoption

Start with the smallest useful set; there is no need to install every skill immediately.

- **Step 1: Minimal set (3–4 skills):** `mk-agents` + `mk-design` (plus `mk-spec` first when requirements are ambiguous) + `mk-implement`.
  - Establish conventions, maintain the authoritative design SSOT (`docs/design/`) and `CHG-*` diffs, then implement and test. Use `mk-spec` upfront to refine ambiguous features to Level 3 before integrating into `mk-design`.
- **Step 2: Team / medium-sized projects (7 skills):** `mk-agents`, `mk-spec`, `mk-design`, `mk-implement`, `mk-qa`, `mk-fix`, `mk-master`.
  - Refine requirements (`mk-spec`), maintain the single design SSOT and change diffs (`CHG-NNNN`), plan tests, investigate bugs, and manage the backlog.
- **Step 3: Full set (16 skills):** the above + `mk-idea`, `mk-reverse`, `mk-tester`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`, `mk-review`, `mk-verify`, `mk-integrate`.
  - Cover ideation, legacy code onboarding, live Web/API QA case execution, audits, change reviews, cross-artifact consistency checks, and periodic team-wide integration audits.

When unsure what to use, ask `mk-master` for a recommendation. For a clearly scoped task, invoke the specialist directly. `mk-master` proposes next steps; it does not automatically run other skills.

---

## 3. Practical Recipes by Scenario

### Scenario A: Starting a New Project (0 to 1)

1. **Explore the idea (`mk-idea`)**
   > "Use `mk-idea` to explore a CLI tool for organizing local notes."
   - Narrow down the concept through discussion. When ready, request a handoff to `mk-spec`.
2. **Define design-ready requirements (`mk-spec`)**
   > "Use `mk-spec` to turn `ideas/note-cli/handoff-to-mk-spec.md` into a specification."
   - Resolve high-priority questions such as `Q-001 [High]`; aim for **Level 3 (ready for design)**.
3. **Document agent conventions (`mk-agents`)**
   > "Inspect this repository and create `AGENTS.md` with `mk-agents`."
4. **Create the design (`mk-design`)**
   > "Use `mk-design` to design the feature based on `docs/spec/`."
   - Review and approve the proposed structure before creating `docs/design/` and initial `CHG-0001` history.
5. **Plan work and tests (`mk-master`, `mk-qa`)**
   > "Use `mk-master` to propose initial tasks from the authoritative design (`docs/design/`) and `CHG-0001`."
   > "Use `mk-qa` to create a test strategy and scenarios under `docs/qa/` from `docs/design/`."
6. **Implement and run tests (`mk-implement`, optionally `mk-tester`)**
   > "Use `mk-implement` to implement `CHG-0001` based on the design and `docs/qa/`."
   - Inspect build and test results. Use `mk-tester` to run existing `mk-qa` cases against a running Web UI or HTTP API and save a summary in `docs/qa/executions/<run-id>/report.md`. Explicitly authorize commits or pushes when desired.
7. **Review and verify (`mk-review`, `mk-verify`)**
   > "Use `mk-review` to review the Git changes without modifying code."
   > "Use `mk-verify` to check requirements, design, implementation, QA, and task consistency."
   - Review reports are not substitutes for actual test results.

### Scenario B: Introducing Skills into an Existing Project

1. **Capture conventions (`mk-agents`)**
   > "Inspect the repository's structure, commands, and conventions, and create `AGENTS.md`."
2. **Perform a baseline health check (three audit skills)**
   - Structure, secrets, and Git hygiene: "Run `mk-project-audit`."
   - Dependencies, CVEs, licenses: "Run `mk-dependency-audit`." External communication, including registry and license lookups, requires prior approval. Without approval, use local evidence and report freshness limitations.
   - Local security and IaC: "Run `mk-security-review`."
3. **Create backlog candidates (`mk-master`)**
   > "Use `mk-master` to organize task candidates from `PAUD-*`, `DAUD-*`, and `SEC-*` findings in `docs/audit/` and `docs/security/`."
   - Approve selected candidates before adding them to `tasks/backlog.md`.

### Scenario B-2: Taking Over a Project with Unknown Specs or Designs (`mk-reverse`)

If source code is available but documentation is missing or unreliable, use `mk-reverse` to understand the observed system before treating it as a specification. Existing `docs/wiki/` content is reference-only; do not delete or overwrite it.

1. **Start with static analysis**
   > "Run `mk-reverse` in `initial` mode. Analyze features, APIs, databases, infrastructure, tests, and integrations incrementally, citing evidence and unexamined areas."
   - Do not change code or live environments, or automatically build, test, or start the application.
   - Break large repositories into manageable feature scopes.
2. **Review the analysis**
   - Read `docs/reverse/README.md` for scope and limitations.
   - Examine `features.md`, `architecture.md`, and `evidence.md` where applicable.
   - Check `questions.md` and `conflicts.md` for unresolved issues.
   - Distinguish **Observed**, **Documented**, **Inferred**, **Unknown**, and **Conflict**. Observed behavior is not automatically the intended requirement.
3. **Handoff to specialist skills**
   > "Use `docs/reverse/handoff/mk-spec.md` with `mk-spec` to draft requirements and open questions."
   > "Use `docs/reverse/handoff/mk-design.md` with `mk-design` to document the existing architecture."
   > "Use `docs/reverse/handoff/mk-qa.md` with `mk-qa` to design tests and identify missing scenarios."
   > "Review task candidates in `docs/reverse/handoff/mk-master.md`; register only approved tasks."
   - Handoff files are **drafts**, not authoritative specifications, designs, QA plans, or tasks. Run each specialist explicitly if cross-skill invocation is unavailable.
4. **Update the analysis later**
   > "Run `mk-reverse` in `update` mode and record changes in `docs/reverse/changes.md`."
   - Preserve existing `REV-*` IDs and human edits. Propose changes instead of overwriting ambiguous ownership.
   - Use `full` for a comprehensive reanalysis and `handoff` to rebuild handoff drafts.

**Distinction:** `mk-reverse` asks "What exists?"; audits ask "What is risky?"; `mk-spec` and `mk-design` decide what becomes authoritative.

### Scenario C: Feature Additions and Requirement Changes

Use stable IDs to track changes and reduce rework. For broad changes, first ask `mk-master` to organize affected documents, tests, and tasks.

1. **Refine change requirements (`mk-spec`, optional for clear small/medium changes)**
   > "Add passkey login requirements to `docs/spec/auth.md` with `mk-spec` and refine to Level 3."
2. **Update authoritative design and emit `CHG-*` (`mk-design`)**
   > "Use `mk-design` to analyze the requirement change and propose updates to the authoritative design (`docs/design/`)."
   - Review the impact and approve changes before updating authoritative designs and adding a `CHG-NNNN` diff entry.
3. **Update test design (`mk-qa`)**
   > "Use `mk-qa` to update test cases and regression scope for `CHG-0002`."
   - Retain existing case IDs where test intent is unchanged; record additions, modifications, and retirements.
4. **Implement (`mk-implement`)**
   > "Use `mk-implement` to implement `CHG-0002`."
   - Include `[CHG-0002]` in commit messages or PR descriptions when relevant; commits and pushes still require explicit authorization.
5. **Review the change (`mk-review`)**
   > "Review the Git diff for `CHG-0002` with `mk-review`; include severity and evidence, but do not fix code."
   - Findings are delivered inline in chat by default (saved to `docs/review/REV-NNN.md` only when explicitly requested). Tests are not run by default.
6. **Verify artifact consistency (`mk-verify`)**
   > "Use `mk-verify` to check passkey-login authoritative design (`docs/design/`), implementation, QA, and task records."
   - Traceability and gaps go to `docs/verify/VER-NNN.md`. Unknowns are not treated as passing.
7. **Update task status (`mk-master`)**
   > "Check unresolved review and verification findings before deciding whether `TASK-0012` meets its completion criteria."

### Scenario C-2: Standalone Technical Research Before Design (`mk-design` `research` mode)

When you need to compare libraries, verify feasibility, or inspect official documentation before committing to a design or ADR:

1. **Run research without mutating authoritative designs**
   > "Use `mk-design` in `research` mode to compare SQLite vs. DuckDB for our local analytics workload, separating facts, trade-offs, and open questions."
   - Writes a non-authoritative report to `docs/design/research/RES-NNNN.md` (`RES-<PREFIX>NNNN.md` in `.developer` mode) without auto-updating designs, ADRs, or `CHG-*`.
   - Any optional PoC requires **separate explicit approval** and stays isolated under `docs/design/research/RES-NNNN/poc/`.
2. **Promote to design only after approval**
   > "Adopt the recommendation in `RES-0001` and switch `mk-design` to `design` mode to update the architecture and ADR."

### Scenario D: Bug Investigation and Fixes

Choose based on how well the cause is understood.

- **Unknown cause, possible requirement/design impact, or need for an investigation record: use `mk-fix`.**
  1. > "Use `mk-fix` to investigate token refresh failures under concurrent requests and propose a fix plan." (Explicitly ask to save under `docs/issues/` if you want persisted records.)
  2. Findings and the fix plan are delivered inline in chat by default (or review `docs/issues/BUG-001/investigation.md`, `fix-plan.md`, and `verification.md` when persistence was requested or resuming an existing record). Even if the initial request says "fix it," do not start downstream changes until the plan has been reviewed and execution explicitly approved.
  3. > "Execute the approved fix plan. Update design/requirements as needed, use `mk-qa` for regression scenarios, and `mk-implement` for code and tests."
     - When persisting under `docs/issues/<id>/`, `mk-fix` updates `fix-plan.md` (`## Execution approval`: `State: Approved`, authorization evidence, approved scope) **before** delegating to `mk-implement`, which verifies that approval record.
  4. After fixes and tests (plus optional `mk-tester` live Web/API re-execution when warranted), run `mk-fix` in **Review** mode to report actual checks, unperformed checks, and residual risks (and record them in `verification.md` when persisting). If the agent cannot invoke another skill, hand off explicitly.
  5. Optionally use `mk-review` for the patch and `mk-verify` when multiple artifacts changed.
- **Clear, localized implementation bug with no specification or design change: use `mk-implement` directly.**
  > "Use `mk-implement` to fix this boundary-condition bug and add a regression test."

### Scenario E: Daily Work and Session Handoffs

Use `mk-master` as a lightweight project coordinator.

- **Start of day:**
  > "Use `mk-master` to summarize progress and recommend what to do next."
  - Reload `backlog.md`, scan current outputs from other `mk-*` skills (unintegrated `docs/spec/`, authoritative `docs/design/` and latest active `CHG-*`/`RES-*`, `RUN-*`, `VER-*`, `INT-F*`, `PAUD-*`/`DAUD-*`/`SEC-*`, plus `REV-*`/`BUG-*` when explicitly requested or active) and read-only Git state to surface unreflected changes as proposed updates, consider blockers and dependencies, and suggest up to three tasks.
  - *(Optional)* If you want agents to append a short `mk-master` handoff summary in chat after major milestones, enable that opt-in rule in `AGENTS.md` via `mk-agents` (other skills still never auto-edit `tasks/` without approval).
- **End of day:**
  > "We're done for today. Save a handoff with `mk-master`."
  - Store confirmed progress, unresolved issues, and next actions in `current.md`; task status remains authoritative in `backlog.md`.
- **Pause/resume ideation:**
  > "Save our progress for today." Then: "Continue the previous idea with `mk-idea`."

### Scenario F: Periodic Audits and Safe Remediation

The three audit skills (`mk-project-audit`, `mk-dependency-audit`, `mk-security-review`) share these modes:

- **`audit` (default):** inspect without changing the audited material; create/update reports as appropriate.
- **`plan`:** propose prioritized fixes, risks, verification steps, and rollback plans.
- **`fix`:** apply only explicitly approved, narrowly scoped changes.
- **`verify`:** recheck existing `PAUD-*`, `DAUD-*`, or `SEC-*` findings and report resolved, unresolved, new, or unverified items.

`mk-security-review` also offers **`design`** for threat analysis of specifications and architecture. **`cloud` is unsupported**: it does not connect to live cloud resources, deploy, or run dynamic cloud tests. Fixes are local only.

Example:
1. "Run `mk-dependency-audit` in `audit` mode."
2. "Prepare a `plan` for `DAUD-001` and `DAUD-002`."
3. "Apply only the approved patch update for `DAUD-001` in `fix` mode, then `verify`."

### Scenario F-2: Pre-Merge Review and Artifact Consistency

1. **Review the diff (`mk-review`)**
   > "Use `mk-review` to review staged, unstaged, and untracked changes, prioritizing newly introduced defects."
   - State the target and comparison baseline. Classify findings as `Critical`, `High`, `Medium`, `Low`, or `Info` and include location, trigger, impact, suggested fix, and confidence.
   - Default to read-only inspection and inline chat output (saving `docs/review/REV-NNN.md` only when explicitly requested); tests are not executed by default.
2. **Decide what to fix**
   > "Assess the evidence for `REV-F001` and propose a handoff to `mk-implement` if remediation is needed."
   - Use `mk-fix` for further root-cause investigation and `mk-design` / `mk-spec` for authoritative design/requirement corrections. No automatic fixes.
3. **Trace authoritative design to artifacts (`mk-verify`)**
   > "Use `mk-verify` to trace `DES-AUTH-001` (`FR-001`) through implementation, QA, and tasks, reporting contradictions and missing evidence."
   - Distinguish `Aligned (static)`, `Mismatch`, `Missing evidence`, `Ambiguous`, `Stale`, and `Not applicable`.
   - Map by requirement IDs and content, not new file-path links between specs and designs. The report may contain evidence locations.
4. **Recheck after approved fixes**
   > "Re-review the changed diff with `mk-review`, then recheck the affected requirements with `mk-verify`."
   - Neither replaces runtime tests. Refer to test execution evidence from `mk-implement`.

**Distinction:** `mk-review` assesses **change quality and defects**; `mk-verify` assesses **cross-artifact consistency and traceability**; `mk-integrate` audits **project-wide structural consistency and library/utility overlap**; `mk-qa` designs **how to test**; `mk-tester` **executes existing `mk-qa` Web/API cases against running targets with evidence**; `mk-implement` **changes code and writes/runs persistent automated tests**.

### Scenario F-3: Running Live Web/API QA Cases (`mk-tester`)

When `mk-qa` scenarios (`docs/qa/scenarios/*.md`) exist and the application or HTTP API is running in an authorized test environment, use `mk-tester` to execute cases interactively and capture evidence without creating persistent automation scripts:

1. **Select target cases and environment**
   > "Run `mk-tester` on `SC-AUTH-001` against `http://localhost:3000` using our local test account, and save the run summary and failure overviews."
   - Confirms target URL, environment, auth, allowed side effects, and available tools (e.g., Playwright CLI/MCP or HTTP client/`curl`). Missing prerequisites result in `BLOCKED` rather than fabricated runs.
2. **Review `docs/qa/executions/<run-id>/report.md` and hand off**
   - Inspect the counts by status and failed case overviews. Redacted screenshots and one-run scripts stay in Git-ignored `.runner/<run-id>/` (`mk-tester` asks user confirmation before appending `/.runner/` to `.gitignore` and refuses to write local details if ignore protection cannot be confirmed).
   - For Web UI cases, `mk-tester` uses relevant Playwright examples under `docs/qa/examples/` as read-only guidance.
   - If `.developer` exists but is malformed, `mk-tester` warns and asks instead of silently falling back to `LOCAL`.
   - Route `FAIL` items to `mk-fix` as failure candidates, and ambiguous/defective cases (`Needs clarification` / `INCONCLUSIVE`) back to `mk-qa`.

### Scenario F-4: Periodic Team Integration Audit (`mk-integrate`)

When multiple features or contributors evolve in parallel, run `mk-integrate` to catch duplicated logic, architectural drift, naming divergence, and overlapping libraries without modifying code:

1. **Run an audit (`incremental`, `full`, or `scope`)**
   > "Run `mk-integrate` in `incremental` mode (or confirm `full`/`scope` on the first run) to check for duplicate logic, overlapping libraries, and architectural drift."
   - Writes an immutable report to `docs/integration/reports/INT-NNN.md` and updates the finding register in `docs/integration/findings.md`.
2. **Triage and hand off**
   - Review `INT-FNNN` findings (`New`, `Existing`, `Resolved`, `Reopened`, `Accepted`, `Unverified`).
   - Route approved actions to owning skills (`mk-design` for architecture/library policy, `mk-implement` for approved refactors, `mk-dependency-audit` for CVE/license/upgrade checks, `mk-master` for approved tasks).

### Scenario G: When You Do Not Know Where to Start

> "Use `mk-master` to assess current progress and blockers, then propose the next priority, suitable skills, and order of work. Show the plan first."

---

## 4. Recommended Routes by Change Size

| Situation | Recommended route |
| :--- | :--- |
| Taking over undocumented code | `mk-reverse` → review evidence/questions → `mk-spec` / `mk-design` / `mk-qa` → approved `mk-master` tasks |
| Reanalyzing existing code | `mk-reverse update` → examine changes/conflicts → update through owning skills |
| New feature | `mk-spec` → `mk-design` → `mk-qa` → `mk-implement` → `mk-review` → `mk-verify` |
| Standalone technology comparison / feasibility study | `mk-design` (`research` mode → `RES-NNNN.md`, optional approved PoC) → approved transition to `mk-design` (`design` mode) |
| Major requirement change | `mk-master` impact planning → `mk-spec` → `mk-design` (update SSOT + `CHG-*`) → `mk-qa` → `mk-implement` → `mk-review` → `mk-verify` |
| Clear small/medium change | (optional `mk-spec` if ambiguous) → `mk-design` (update SSOT + `CHG-*`) → `mk-qa` as needed → `mk-implement` → focused `mk-review` |
| Minor UI fix or local refactor | `mk-implement`; add `mk-review` and other skills if behavior, design, or regression risk warrants it |
| Bug with unknown cause | `mk-fix` investigation/plan → approval → relevant specs/design/QA → `mk-implement` → `mk-fix` verification record; optionally `mk-review` / `mk-verify` |
| Git diff or PR review | `mk-review` → inspect findings → approved `mk-implement` / `mk-fix` remediation → re-review |
| Live Web UI / HTTP API QA case execution | `mk-qa` (existing `SC-`/`TC-` cases) → `mk-tester` (`RUN-*`) → `mk-fix` for `FAIL` candidates / `mk-qa` for ambiguous cases |
| Cross-artifact consistency check | `mk-verify` → inspect traceability and evidence gaps → hand off to authoritative skill owners |
| Periodic team integration & library overlap audit | `mk-integrate` (`incremental` / `full` / `scope`) → triage `INT-FNNN` findings → hand off to `mk-design` / `mk-implement` / `mk-dependency-audit` / `mk-master` |
| Dependency update | `mk-dependency-audit` → impact assessment → approved fix and verification |
| Security improvement | `mk-security-review` (local) → hand off to specs, design, QA, and implementation as appropriate |

---

## 5. Eight Tips for Effective Use

1. **Use `mk-spec` Level 3 as a design-readiness milestone.**
   - Level 1–2 drafts can be useful, but unresolved high-priority `Q-xxx [High]` questions increase rework. Aim for Level 3 before committing to a substantial design.
2. **Respect approval gates and the limits of "decide for me."**
   - Delegating low-risk, reversible decisions is fine. Large changes, public API or authentication/authorization changes, and potential data loss require confirmation before implementation. Commits and pushes require explicit instructions.
   - Major dependency upgrades require package-by-package approval. `mk-project-audit` proposes secret-related remediation rather than applying it; directory moves require separate approval.
3. **Do not mix sources of truth.**
   - If implementation reveals a design/requirement conflict, hand it back to `mk-design` (or `mk-spec` if upstream requirements are ambiguous) rather than silently rewriting `docs/design/`. Task status belongs in `backlog.md`; implementation history belongs in Git. `docs/design/history/` tracks design change diffs (`CHG-*`), not implementation progress. Do not create `implementation/pending.md` as a design-side progress ledger.
   - For existing/migrating projects where `docs/design/` still cites `FR-*`/`AC-*` IDs without their behavior/AC body yet, downstream skills automatically fall back to `docs/spec/` and suggest integrating them via `mk-design`, so you can migrate incrementally on future changes rather than rewriting everything at once.
4. **Include stable IDs in prompts, commits, and PR descriptions.**
   - Examples: `FR-001`, `DES-AUTH-001`, `CHG-0002`, `RES-0001`, `TC-AUTH-001`, `RUN-LOCAL-20261213054205`, `BUG-001`, `TASK-0005`, `PAUD-001`, `DAUD-001`, `SEC-001`, `REV-F001`, `VER-F001`, `INT-F001`. IDs help agents find the correct scope and evidence.
5. **Use bundled structural validation scripts.**
   - Pass the project root to `mk-design` scripts `scripts/validate_design.py` and `scripts/check_traceability.py`; pass `backlog.md` to `mk-master` scripts `scripts/validate_backlog.py` and `scripts/analyze_dependencies.py`. These catch structural issues such as duplicate IDs, broken local links, and dependency cycles; they do not prove requirements or design correctness.
6. **Separate reverse engineering from formal requirements.**
   - What `mk-reverse` observes in code is not proof of intended behavior. Review `REV-*` evidence and resolve inferences or conflicts with `mk-spec` / `mk-design` before making them authoritative. Preserve human-confirmed notes on reanalysis and disclose unexamined areas.
7. **Do not confuse review, static verification, QA design, and runtime testing.**
   - `mk-review` evaluates bounded changes; `mk-verify` checks artifact relationships; `mk-qa` designs cases and planned coverage (`coverage.md`). None of them run tests. Use `mk-implement` for persistent automated tests and `mk-tester` for live execution of existing `mk-qa` Web/API cases, always documenting what was not run.
8. **Use a gitignored `.developer` prefix for multi-developer teams.**
   - To prevent filename and ID collisions across branches, use `mk-agents` to enable multi-developer mode in `AGENTS.md` (or onboard an existing project that already requires `.developer`). `mk-agents` verifies `/.developer` in `.gitignore` and `git ls-files`, creates `<project-root>/.developer` with `prefix=KOU` (`[A-Z][A-Z0-9]{1,5}`, starting with an uppercase letter), and leaves shared `AGENTS.md` untouched during onboarding-only runs.
   - Never commit `.developer` or write personal prefixes in `AGENTS.md`. If `.developer` is missing in multi-developer mode or malformed, other skills pause ID allocation, warn/ask the user, and guide setup via `mk-agents` (read-only skills never write `.developer` or `.gitignore`). `mk-tester` uses a UTC timestamp rather than a sequence, e.g. `RUN-KOU-20261213054205`.

---

## 6. Using Bundled Coding Rules and Companion Tools

In addition to the 16 skills, `s66-mk-skills` includes **14 reusable source rules** and **companion tools**:

- **Core rules (`rules/core/`):** `ai-agent-general.md`, `architecture.md`, `change-management.md`, `security-general.md`, and `testing.md` (aligned with skill read-only boundaries, approval gates, and Git safeguards).
- **Language rules (`rules/language/`):** `bash.md`, `c.md`, `cpp.md`, `go.md`, `kotlin.md`, `python.md`, `rust.md`, `swift.md`, and `typescript.md` (glob-activated, deferring to repository linters/formatters and check-only validation).
- **Generating rules & installing skills (`tools/rule-gen/`):**
  ```sh
  uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../my-project --with-skills --with-claude --dry-run
  ```
  Generates Copilot (`.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`), Antigravity (`.agents/rules/*.md`), and optionally Claude Code (`.claude/rules/*.md`) rules, and copies skills when `--with-skills` is passed. Existing files at generated target paths are overwritten when content differs (unrelated custom files without the generated marker are preserved, and symlinks are refused).
- **Copying generated `.github` / `.agents` (`tools/copy-skills/`):** Copies already-generated `.github` and `.agents` folders to another target directory (overwriting differing files).
- **Maintainer tools:** `tools/sync-artifact-dictionary/` keeps all 16 `skills/*/references/artifact-dictionary.md` files synced with `docs/artifact-dictionary.md`; `tools/refactor-skill/SKILL.md` audits, modernizes, and optimizes skills without over-compressing or weakening guardrails.
