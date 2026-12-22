# mk-fix Specification

- Version: 1.0.1
- Status: Q1–Q4 finalized
- Target Environment: File-capable AI agents such as GitHub Copilot / Gemini Antigravity CLI
- Purpose: Bug investigation, root cause verification, impact analysis, fix planning, and handoff to required mk-series skills

## 1. Problem Statement

Existing `mk-spec` handles clarifying requirements and specifications, but bugs do not always originate from specifications. Changing specifications or applying fixes without first isolating implementation mistakes, design issues, environment differences, data anomalies, race conditions, or external dependencies leads to incorrect fixes and unnecessary document changes.

`mk-fix` serves as the entry point for bug handling, responsible for evidence-based investigation and selecting appropriate downstream skills.

## 2. Purpose & Responsibilities

1. Organize bug symptoms, expected behavior, actual behavior, and reproduction conditions.
2. Investigate specifications, design, code, logs, and environment, and form and verify root-cause hypotheses.
3. Record root-cause confidence, direct/indirect impacts, and regression risks.
4. Select a minimal, safe fix approach and the required downstream skills.
5. Persist investigation, decisions, and handoff information in Markdown so work can be resumed mid-way.
6. If behavior matches the specification rather than being a bug, do not modify anything and explain the discrepancy.

**Principle:** `mk-fix` itself does not handle implementation; it handles investigation, approach decisions, and orchestration. Only when the user also requests a fix does it attempt handoff and invocation of downstream skills in an available execution environment.

## 3. Scope and Out of Scope

### 3.1 In Scope
- Bugs in web apps, mobile apps, CLIs, backends, libraries, cloud configurations, etc.
- Exceptions/crashes, functional malfunctions, display anomalies, performance degradation, race conditions, data inconsistencies, and configuration/environment-dependent issues (including `FAIL` bug candidates from `mk-tester`'s `docs/qa/executions/<run-id>/report.md`)
- Handoff to regression test design after bug fixes
- Recurrence-prevention review of fixed bugs

### 3.2 Out of Scope
- Defining requirements for new features (`mk-spec`)
- Directly editing design documents (`mk-design`)
- Directly modifying application code (`mk-implement`)
- Directly editing test scenarios (`mk-qa`)
- Directly editing task management ledgers (`mk-master`)
- Substituting for a comprehensive security audit (`mk-security-review`)

## 4. Operating Modes

| Mode | Content | Implementation Changes |
|---|---|---|
| `Investigate` | Symptom organization, reproduction check, root-cause analysis, evidence collection | None |
| `Plan` (Default) | Investigate + fix proposals, impact, and downstream skill selection | None |
| `Fix` | Plan + execution requests/handoff to required downstream skills | Handled by downstream skills |
| `Review` | Review fix details, recurrence prevention measures, and residual risks | None |

User's explicit specification takes precedence. Treat simple "investigate" requests as `Investigate`, bug consultations as `Plan`, and explicit "fix" requests as intending `Fix`. However, present the investigation and plan and receive an execution request from the user before invoking downstream skills. Even in `Fix`, if investigation evidence is insufficient, hold off rather than proceeding with risky changes.

## 5. Input Information

- User's bug report, reproduction steps, expected behavior, actual behavior
- Occurrence environment, version, timestamp, frequency, impact scope
- Error messages, stack traces, logs, screenshots
- `AGENTS.md`, specifications, design documents, existing issue/fix records
- Source code, test code, Git diffs/commit history
- Related information on dependency libraries or external services (when needed)

If inputs are insufficient, prioritize asking for information with the highest diagnostic value. Do not transcribe secrets, credentials, or personal information into logs.

## 6. Investigation & Diagnosis Workflow

1. **Intake & Classification**: Organize symptoms, gap between expected and actual behavior, severity, reproduction frequency, and occurrence environment.
2. **Basis Check**: Read specifications and design documents to identify the basis for expected behavior. If undefined, hold as a specification issue.
3. **Reproduction Strategy**: Define reproduction steps, required data, and observation points. Verify in a safe environment if possible.
4. **Hypothesis Generation**: List multiple possible causes, attaching supporting evidence, falsification conditions, and verification methods to each hypothesis.
5. **Hypothesis Verification**: Isolate causes using evidence such as code, logs, diffs, configurations, and test results.
6. **Cause Determination**: Classify as `Confirmed` / `Probable` / `Unconfirmed` / `Not a bug`. Do not treat guesses as confirmed causes.
7. **Impact Analysis**: Check direct impacts, indirect impacts on shared logic/related features, regression risks, and impacts on data migration/compatibility.
8. **Fix Strategy**: Organize minimal change proposal, alternatives, trade-offs, required skills, and verification items.
9. **Handoff**: In `Fix` mode, pass sequentially to required downstream skills. If execution is not possible, leave concrete handoff materials.
10. **Record & Resume**: Save investigation results and remaining issues, and resume from existing records next time.

### 6.1 Safety of Reproduction & Diagnostic Commands

- Read operations, static analysis, and log checks for investigation are permitted.
- Local test and reproduction commands are executed only when permitted by the user's request scope and project rules and confirmed safe.
- Do not automatically execute production changes, destructive commands, external transmissions, or operations with billing or side effects. Obtain explicit approval if needed.
- Even when reproduction fails, distinguish between checks performed and checks not performed.

## 7. Fix Route Determination

| Determination | Recommended Route | Condition |
|---|---|---|
| Simple implementation defect not matching spec | `mk-implement` | Expected specification is clear; no design change needed |
| Design inconsistency or structural issue | `mk-design` → `mk-implement` | Design change is needed |
| Missing/contradictory spec or change request | `mk-spec` → `mk-design` (if needed) → `mk-implement` | Expected behavior needs to be finalized |
| Not a bug; matches specification | Record investigation results; suggest `mk-spec` if needed | Only when there is a request to change the specification |
| Cause undetermined | Continue investigation or present confirmation items | Do not finalize fix strategy |

Fix scale (Small / Medium / Large) is reference information; prioritize **whether a specification change is needed and impact on design** when deciding the route. Do not run every skill every time.

### 7.1 Execution Conditions for Downstream Skills

- Direct invocation between skills depends on the capabilities of the execution environment. If invocation is possible, follow the conventions of the target skill.
- If no invocation capability exists, output handoff information clearly stating the next skill to use, inputs, purpose, and acceptance criteria.
- Do not automatically invoke downstream skills in `Plan` mode.
- In `Fix` mode, present the investigation and plan to the user and proceed with necessary processing within the scope requested by the user after review; however, do not make specification change decisions or perform high-risk operations without approval.
- If processing results from a downstream skill cannot be obtained, do not record it as completed.

### 7.2 Integration with mk-qa

When a fix is determined necessary, include the following in handoff candidates to `mk-qa`:

- Reproduction conditions and expected results capable of detecting the failure
- Root cause or unconfirmed cause hypotheses
- Fix targets and related features
- Areas requiring regression testing
- Test viewpoints to add, modify, or retire

`mk-qa` updates the test design. `mk-fix` does not directly edit test scenarios.

## 8. Artifact Storage Location

To avoid duplicating `mk-master` task management, `mk-fix` handles **technical investigation records only**. **By default, deliver findings and fix plans inline in chat without creating files.** Persist under `docs/issues/` at the project root only when explicitly requested by the user or when resuming an existing issue record (follow user specification if another location is given).

```text
docs/
  issues/
    BUG-001/
      investigation.md
      fix-plan.md
      verification.md
```

| File | Content |
|---|---|
| `investigation.md` | Symptoms, environment, expected/actual, reproduction conditions, hypotheses, evidence, cause confidence, unconfirmed items |
| `fix-plan.md` | Fix strategy, alternatives, impact scope, required downstream skills, handoff conditions, risks |
| `verification.md` | Facts confirmed during reproduction/diagnosis, post-fix verification plan, regression test candidates, distinction between executed/unexecuted |

- Use `BUG-NNN` as the bug ID, prioritizing existing management IDs if present.
- Preserve existing file contents and perform delta updates during additional investigation.
- Record timestamps, evidence, and status in investigation records so work can resume even if the conversation is interrupted.
- Do not create file path links to specifications or design documents; reference via requirement IDs, design identifiers, and descriptions.
- "Confirmed" in `verification.md` is limited to actually observed/executed items. Distinguish unexecuted checks as plans.

## 9. Record Templates

### 9.1 investigation.md

```markdown
# BUG-001 Investigation Record

## Status
Investigating

## Symptoms
...

## Expected Behavior and Basis
...

## Actual Behavior
...

## Reproduction Conditions & Environment
...

## Evidence
- Observed logs, stack traces, code locations, related diffs (excluding sensitive values)

## Cause Hypotheses
| Hypothesis | Supporting Evidence | Falsification / Verification Method | Status |
|---|---|---|---|

## Cause Determination
- Determination: Unconfirmed
- Basis: ...

## Questions & Confirmations
- [ ] Q1. ...

## Investigation History
- Checks performed and results: ...
```

### 9.2 fix-plan.md

```markdown
# BUG-001 Fix Plan

## Fix Necessity
...

## Recommended Approach and Rationale
...

## Alternatives & Risks
...

## Impact Scope
- Direct: ...
- Indirect: ...
- Regression: ...
- Compatibility / Data / Security: ...
- Undetermined: ...

## Downstream Skills
- mk-spec: Needed / Not needed and reason
- mk-design: Needed / Not needed and reason
- mk-implement: Needed / Not needed and reason
- mk-qa: Handoff for regression test design
- mk-master: Handoff of candidate tasks (do not edit directly)

## Acceptance Criteria
...

## Execution Approval
- Status: Pending review / Approved for listed scope / Superseded
- User Approval Basis: ...
- Approved Scope: ...

## Handoff Status
Not started
```

### 9.3 verification.md

```markdown
# BUG-001 Verification Record & Plan

## Completed Diagnosis
- Commands/operations, environment, observed results, evidence

## Post-Fix Verification Plan
- Resolution confirmation via reproduction steps
- Regression checks for related features

## Handoff to mk-qa
- Target features, test viewpoints, expected results, undetermined items

## Unexecuted Checks
- ...

## Residual Risks
- ...
```

## 10. Status Management

Technical investigation statuses for bugs follow this baseline:

`New` → `Investigating` → `Root cause identified` → `Fix planned` → `Handed off` → `Verified` / `Closed`

- `Blocked`: Insufficient information or awaiting approval. Can transition from any state.
- `Not a bug`: Confirmed to match the specification. Evidence is mandatory.
- `Verified`: Used only when post-fix verification results are actually confirmed. Do not assign merely upon creating a plan in `mk-fix`.
- `Closed`: Used only when completion of bug handling is confirmed by external results or user decision.

Do not change `mk-master` progress, priorities, or task statuses. Hand off only necessary candidate tasks.

## 11. Self-Review

- Are symptoms confused with expected specifications?
- Do cause hypotheses have evidence and falsifiable verification methods?
- Are confirmed causes distinguished from probable/estimated causes?
- Was the possibility of a minimal fix considered?
- Was the need for specification/design changes judged appropriately?
- Were direct impacts, indirect impacts, and regression risks considered?
- Are inputs and acceptance criteria passed to downstream skills concrete?
- Are executed verifications distinguished from unexecuted plans?
- Are existing records and IDs preserved without creating duplicate tasks?
- Are sensitive information and dangerous operations excluded?

## 12. Acceptance Criteria

- [ ] Can organize symptoms, expected, actual, and environment from a bug report.
- [ ] Can organize multiple cause hypotheses and verification methods.
- [ ] Clearly states cause confidence and does not treat unconfirmed causes as confirmed.
- [ ] Does not arbitrarily fix behavior that matches the specification.
- [ ] Can select the downstream route depending on whether the issue lies in specification, design, or implementation.
- [ ] Does not require unnecessary specification/design document updates for small implementation mistakes.
- [ ] Distinguishes `Investigate` / `Plan` / `Fix` / `Review` modes.
- [ ] Does not make code changes in `Plan`.
- [ ] In `Fix`, hands off to downstream skills within what the environment permits, without falsely reporting unexecuted items as completed.
- [ ] Can pass regression test design candidates to `mk-qa`.
- [ ] Can save investigation, plan, and verification Markdown files in `docs/issues/BUG-NNN/`.
- [ ] Can delta-update existing records and resume mid-way.
- [ ] Can avoid destructive operations in production environments and exposure of sensitive information.

## 13. Questions & Confirmations (Confirmed Decisions)

The following Q1–Q4 were finalized by user responses:

- [x] **Q1. Storage Location**: Default to `docs/issues/BUG-NNN/`. Separate roles from `mk-master` management info and maintain mapping with existing IDs.
- [x] **Q2. Automatic Execution in Fix Mode**: Execute downstream skills only when the user reviews the investigation and plan and requests fix execution. If unsupported by the environment, create handoff materials.
- [x] **Q3. Diagnostic Commands**: Local safe reproduction and tests are permitted; production changes and destructive operations require prior approval.
- [x] **Q4. Bug ID**: Prioritize existing IDs; otherwise issue `BUG-NNN`.

## 14. Change History

- v1.0.1: Reflected answers to Q1–Q4. Changed storage location to `docs/issues/BUG-NNN/` and made fix execution request after plan review mandatory in `Fix` mode.

## 15. Original Requirements

- Rather than uniformly using `mk-spec` for bugs and defects, investigate with a dedicated `mk-fix` and hand off to `mk-design`, `mk-implement`, etc., as needed.
- `mk-fix` handles bug investigation and routing to the appropriate fix process without duplicating responsibilities of existing mk-series skills.
