# How-To Guide: Mastering `s66-mk-skills`

[日本語版 (Japanese)](./howto.ja.md)

This guide explains how the 11 `mk-*` skills fit together across the software development lifecycle and provides practical recipes for getting the most out of them in day-to-day work.

---

## 1. Big Picture: How the 11 Skills Fit Together

Each skill owns a distinct **source of truth** so that requirements, designs, QA cases, tasks, and implementation history never conflict or duplicate each other.

- In generated design documents, refer to specifications by requirement ID or an identifiable heading; do not include specification file paths, URLs, or links. Links between design documents are allowed.
- In QA artifacts and bug records, use IDs or identifiable descriptions rather than filesystem-path links to specifications or designs.

```mermaid
flowchart LR
    Idea["mk-idea<br/>(ideas/&lt;slug&gt;/)"] --> Spec["mk-spec<br/>(docs/spec/)"]
    Spec --> Design["mk-design<br/>(docs/design/)"]
    Spec --> QA["mk-qa<br/>(docs/qa/)"]
    Design --> QA
    Design --> Impl["mk-implement<br/>(Code, Tests &amp; Git)"]
    QA -. "TC- cases as test input" .-> Impl
    Fix["mk-fix<br/>(docs/issues/)"] -. "Route by root cause" .-> Spec
    Fix -.-> Design
    Fix -.-> Impl
    Fix -. "Regression test design" .-> QA
    Master["mk-master<br/>(tasks/)"] -. "Backlog &amp; handoff" .-> Spec
    Master -.-> Design
    Master -.-> Impl
    Agents["mk-agents<br/>(AGENTS.md)"] -. "Project rules" .-> Impl
    Audit["mk-project-audit<br/>mk-dependency-audit<br/>mk-security-review"] -. "Findings (PAUD / DAUD / SEC)" .-> Master
```

### Artifact & ID Cheat Sheet

| Skill | Role / Source of Truth | Default Path | Stable IDs | Modifies Source Code? |
| :--- | :--- | :--- | :--- | :--- |
| **mk-idea** | Brainstorming & idea journals | `ideas/<slug>/` | `IDEA-001`, `DEC-001` | No |
| **mk-spec** | Authoritative requirements & readiness gate | `docs/spec/*.md` | `FR-001`, `NFR-001`, `UC-001`, `AC-001`, `Q-001` | No |
| **mk-design** | Software design, diagrams, ADRs, change history | `docs/design/` | `DES-AREA-001`, `CHG-0001`, `ADR-0001` | No |
| **mk-implement** | Code & automated test implementation | Repository source & tests | References `CHG-NNNN`, `DES-*`, `TC-*` | **Yes** |
| **mk-qa** | QA test plans, scenarios, cases & coverage | `docs/qa/` | `SC-AREA-001`, `TC-AREA-001`, `QA-Q001` | No (design only) |
| **mk-fix** | Bug investigation, root cause & gated fix plan | `docs/issues/<id>/` | `BUG-001` (or existing issue ID) | No (delegates) |
| **mk-master** | Epics, tasks, dependencies & session handoff | `tasks/` (or `issues/`) | `EPIC-0001`, `TASK-0001`, `DEC-0001` | No |
| **mk-agents** | Coding-agent project guidance | `AGENTS.md` | — | No |
| **mk-project-audit** | Repo hygiene, conventions & current-file secrets | `docs/audit/project-audit.md` | `PAUD-001` | Only in approved `fix` mode (never secrets) |
| **mk-dependency-audit** | CVEs (OSV/NVD), licenses & package updates | `docs/audit/dependency-audit.md` | `DAUD-001` | Only in approved `fix` mode |
| **mk-security-review** | Local IaC, Web API & mobile security review | `docs/security/*.md` | `SEC-001`, `ST-001` | Only in approved `fix` mode |

---

## 2. Start Small: Gradual Adoption

You do not need to use all 11 skills on day one. Pick the tier that matches your project:

- **Tier 1 — Lightweight Starter (3 skills):** `mk-agents` + `mk-spec` + `mk-implement`
  - Establish repository rules, write concise specs, and implement with test verification.
- **Tier 2 — Structured Delivery (7 skills):** Add `mk-design`, `mk-qa`, `mk-fix`, `mk-master`
  - Track architecture changes (`CHG-NNNN`), design QA coverage before/alongside coding, investigate bugs systematically, and keep a resumable backlog.
- **Tier 3 — Full Lifecycle & Governance (All 11 skills):** Add `mk-idea`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`
  - Explore rough product concepts before committing to specs, and run periodic hygiene, dependency, and security reviews.

---

## 3. Scenario-by-Scenario Playbooks

### Scenario A: New Project from Scratch (0 → 1)

1. **Explore the concept (`mk-idea`)**
   > *"Use mk-idea to brainstorm a lightweight CLI tool for managing local project notes."*
   - Iterate freely. When you have a clear direction, ask: *"Create a handoff to mk-spec."*
2. **Turn the concept into a design-ready spec (`mk-spec`)**
   > *"Use mk-spec to turn `ideas/note-cli/handoff-to-mk-spec.md` into a specification."*
   - Answer high-priority questions (`Q-001 [高]`) until the readiness gate reaches **Level 3 (`設計着手可能`)**.
3. **Set up agent rules (`mk-agents`)**
   > *"Use mk-agents to inspect this repository and create `AGENTS.md`."*
4. **Create the software design (`mk-design`)**
   > *"Use mk-design to create an initial design under `docs/design/` from `docs/spec/`."*
   - Review the proposed architecture, approve it, and confirm `CHG-0001` is recorded in `docs/design/history/`.
5. **Break down tasks (`mk-master`) & design tests (`mk-qa`)**
   > *"Use mk-master to propose initial Epics and Tasks from `docs/spec/` and `docs/design/`."*
   > *"Use mk-qa to create an initial test plan and scenarios under `docs/qa/`."*
6. **Implement and verify (`mk-implement`)**
   > *"Use mk-implement to implement `CHG-0001` using `docs/design/` and `docs/qa/`."*
   - Review verification results. Explicitly request a commit or push if you want the agent to perform it.

---

### Scenario B: Onboarding an Existing Repository

1. **Ground the agent in existing conventions (`mk-agents`)**
   > *"Inspect this repository and generate `AGENTS.md` with mk-agents."*
2. **Baseline project health (Audit skills)**
   - Repository hygiene & secrets: *"Run a project audit with mk-project-audit."*
   - Dependencies & licenses: *"Run a dependency audit with mk-dependency-audit."* All external network activity requires prior approval, not just OSV/NVD lookups. Without approval, the audit uses local evidence and reports freshness limitations.
   - Security & IaC: *"Run a local security review with mk-security-review."*
3. **Triage findings into a backlog (`mk-master`)**
   > *"Use mk-master to propose follow-up tasks from `docs/audit/` and `docs/security/` findings (`PAUD-*`, `DAUD-*`, `SEC-*`)."*
   - Approve only the candidate tasks you actually want to track.

---

### Scenario C: Feature Additions & Specification Changes

When requirements change after initial launch, follow the traceable change loop:

1. **Update the specification (`mk-spec`)**
   > *"Update `docs/spec/auth.md` with mk-spec to support passkey login, and re-evaluate readiness."*
2. **Analyze impact & update design (`mk-design`)**
   > *"Use mk-design to analyze the spec change impact on `docs/design/` and propose updates."*
   - Review the impact analysis and explicitly approve before `mk-design` edits authoritative design docs and creates a new `CHG-NNNN` history entry.
3. **Update QA design (`mk-qa`)**
   > *"Use mk-qa to update test scenarios and regression coverage for `CHG-0002`."*
4. **Implement the change (`mk-implement`)**
   > *"Use mk-implement to implement `CHG-0002`."*
   - Include the relevant change ID, such as `[CHG-0002]`, in the commit message or PR description. The change ID does not authorize a commit or push.
5. **Reconcile tasks (`mk-master`)**
   > *"Use mk-master to mark `TASK-0012` done and check dependent tasks."*

---

### Scenario D: Investigating and Fixing Bugs

Choose between `mk-fix` and `mk-implement` based on certainty and scope:

- **Use `mk-fix`** when the root cause is unclear, the bug may involve spec/design ambiguity, or you want a preserved investigation record (`docs/issues/BUG-NNN/`).
  1. Investigate & plan: *"Use mk-fix to investigate why token refresh fails on concurrent requests and propose a fix plan."*
  2. Review `investigation.md`, `fix-plan.md`, and `verification.md`.
  3. Explicitly request execution of the reviewed plan before any downstream skill changes specifications, designs, QA artifacts, or code, even if the original request was to fix the bug. For example: *"Execute the reviewed `BUG-001` plan. If needed, have `mk-qa` design regression cases before `mk-implement` applies the fix."*
  4. After the fix, use `mk-fix` to record checks actually performed, checks not run, and remaining risks. If the environment cannot invoke another skill directly, use the handoff to request the next step separately.
- **Use `mk-implement` directly** for small, localized, unambiguous defects where specs and designs are clearly valid and no formal investigation record is needed.

---

### Scenario E: Daily Session Resumption & Handoff

Use `mk-master` as your lightweight Scrum master across coding sessions:

- **Start of day:**
  > *"Use mk-master: what is the current project status, and what should I work on next?"*
  - `mk-master` re-reads `tasks/backlog.md`, checks blockers/dependencies, and recommends up to 3 tasks.
- **End of day:**
  > *"Use mk-master: done for today—save the session handoff."*
  - `mk-master` updates `tasks/current.md` with verified progress, open issues, and next actions.
- **Pause an ideation session:**
  > *"Use mk-idea: let's stop here for today and save our notes."*
  - Resume later with: *"Continue our previous idea with mk-idea."*

---

### Scenario F: Periodic Audits & Safe Remediation

All three audit skills (`mk-project-audit`, `mk-dependency-audit`, `mk-security-review`) share a consistent mode model:

- **`audit` (default):** Read-only inspection and report generation.
- **`plan`:** Ranked remediation options, risks, validation steps, and rollback plans (no code edits).
- **`fix`:** Minimal, explicitly approved local edits only.
- **`verify`:** Re-check existing finding IDs (`PAUD-*`, `DAUD-*`, `SEC-*`) and report resolved / unresolved / new / unverified items.

`mk-security-review` also supports **`design`** for reviewing specs and architecture. **`cloud` is not supported.** The skill stays local even in `fix` mode: it never accesses live cloud accounts, deploys, or performs dynamic testing.

Example sequence:
1. *"Run `mk-dependency-audit` in audit mode."*
2. *"Prepare a remediation plan for `DAUD-001` and `DAUD-002`."*
3. *"Apply the patch update for `DAUD-001` in fix mode and verify."*

---

## 4. Tips for Mastering `s66-mk-skills`

1. **Use `mk-spec` Level 3 as your design gate**
   - Level 1–2 specs are great for rapid drafting, but avoid starting `mk-design` until high-priority blockers (`Q-xxx [高]`) are resolved and readiness reaches Level 3.
2. **Understand approval gates and "decide for me"**
   - Saying *"decide for me"* / *"任せる"* delegates only low-risk, reversible choices. `mk-implement` requires approval before large changes and pauses for high-impact changes such as changes to public API contracts or authentication/authorization models, or possible data loss, regardless of size. Commits and pushes require explicit authorization.
   - `mk-dependency-audit` requires package-specific confirmation for major upgrades. `mk-project-audit` only proposes secret remediation and requires separate approval for directory moves.
3. **Keep each source of truth clean**
   - Do not ask `mk-implement` to rewrite specs or designs, and do not treat `docs/design/history/` or `tasks/current.md` as a completion database. Let each artifact own its exact scope (`docs/spec/` = what, `docs/design/` = how, `docs/qa/` = what to verify, `tasks/backlog.md` = work queue, Git = implementation history).
4. **Reference stable IDs across tools**
   - Mentioning `FR-001`, `DES-AUTH-001`, `CHG-0002`, `TC-AUTH-001`, `BUG-001`, `TASK-0005`, `PAUD-001`, `DAUD-001`, or `SEC-001` in prompts and commit messages makes cross-skill handoffs fast and unambiguous.
5. **Run the built-in validation scripts when available**
   - `mk-design` includes `scripts/validate_design.py` and `scripts/check_traceability.py`.
   - `mk-master` includes `scripts/validate_backlog.py` and `scripts/analyze_dependencies.py`.
   - Running these after structural edits catches duplicate IDs, broken links, or circular task dependencies immediately.
