# mk-qa Specification

- Version: 1.0.0
- Status: Draft specification finalized
- Target: File-capable AI agents such as GitHub Copilot / Gemini Antigravity CLI
- Artifact root: `docs/qa/`

## 1. Purpose

`mk-qa` is a skill that analyzes specifications, design documents, and source code as needed to create and maintain **test designs, test scenarios, and concrete test cases** in Markdown for software quality. It does not execute tests and does not generate test code. It performs delta updates and regression test design by default for new feature additions, specification changes, design changes, feature deprecations, and bug fixes.

## 2. Scope and Out of Scope

### 2.1 In Scope
- Functional and non-functional test design
- Analysis of test targets, quality risks, and test viewpoints
- Selection of test levels, test techniques, and priorities
- Creation of scenarios, cases, test data, preconditions, steps, and expected results
- Traceability between requirements and tests, and design-level coverage evaluation
- Delta updates to existing artifacts, change impact analysis, and regression test planning
- Reporting ambiguities, omissions, inconsistencies, and testability issues in specifications and design
- Self-review and correction of artifacts

### 2.2 Out of Scope / Prohibitions
- **Executing** applications, CLIs, APIs, tests, builds, etc. (Execution of existing cases against a running Web UI / HTTP API and summarizing into `docs/qa/executions/<run-id>/report.md` is handled by `mk-tester`)
- Generating or executing test code or automation scripts
- Modifying application code, specifications, design documents, or `mk-master` management files
- Fabricating or recording execution results, pass/fail outcomes, or measured code coverage
- Finalizing unknown expected results by guessing
- Unconditionally regenerating all existing test cases

Read-only file references and Git diff references are permitted. If source code behavior differs from the specification, treat the specification as authoritative and report the inconsistency.

## 3. Inputs and Priority

1. User's target scope and explicit instructions
2. Authoritative design documents `docs/design/` (primary basis for current behavior, contracts, acceptance criteria, and structure) and target `CHG-*` on updates
3. Existing `docs/qa/` artifacts (when updating)
4. `docs/spec/` (fallback only when no design exists yet or when explicitly requested)
5. Obtainable Git diffs, and source code, existing test assets, and `AGENTS.md` as needed

Even when documents are missing, proceed with design within the scope of available evidence and record unconfirmed items and constraints. Do not assert expected behavior solely from source code. If specifications and design conflict, record the conflict and leave the corresponding expected result undetermined.

## 4. Operating Modes

| Mode | Condition | Action |
|---|---|---|
| New Design | No existing design in `docs/qa/` | Newly create test plan, scenarios, cases, and traceability matrix |
| Delta Update | Existing design exists and additions/changes/deprecations are identifiable | After impact analysis, add/update/retire only affected items |
| Review | Existing design exists and changes cannot be identified | Check coverage and quality, and apply only necessary improvements |

The mode is determined automatically, but a user-specified mode takes precedence. When evidence of changes is insufficient, do not guess changes; treat it as a Review and leave confirmation items.

## 5. Test Design Procedure

1. Check the project type, input materials, target scope, and existing QA artifacts.
2. Extract requirements, features, states, data, interfaces, and non-functional requirements.
3. Organize quality risks according to severity, likelihood, impact scope, and amount of change.
4. Extract test viewpoints such as normal cases, error cases, boundaries, state transitions, concurrency, and failure recovery.
5. Select appropriate techniques (equivalence partitioning, boundary value analysis, decision tables, state transition, pairwise, use case, error guessing, risk-based) and record the rationale.
6. Choose appropriate test levels from unit, component, integration, system, E2E, and non-functional. Do not force unnecessary levels.
7. Create scenarios and cases. Document preconditions, concrete data, operations, and objective expected results executable by a human.
8. Check mapping between requirements/risks and tests, and record uncovered, duplicate, and undetermined items.
9. Perform a self-review, fix correctable defects, and clearly state residual risks.
10. Newly create or delta-update artifacts in `docs/qa/`, and leave change history.

### 5.1 Priority
- **High**: Core features, or risks leading to major data loss, privilege escalation, or service outage
- **Medium**: Normal features, general failures, or boundary conditions
- **Low**: Cases with limited impact

Treat priority as a relative risk assessment and record the rationale. Keep the number of test cases sufficient and minimal on a risk basis without cutting critical conditions.

### 5.2 Non-Functional Testing
Select performance, security, availability, reliability, accessibility, compatibility, usability, data protection/recovery, etc., according to target characteristics. If measurement conditions, environments, or pass criteria are undefined, record them as confirmation items. If `mk-security-review` audit results are available, reflect them in test viewpoints, but do not perform audits or execution on its behalf.

## 6. Artifacts and Storage Rules

Save everything under `docs/qa/` at the project root. Exceptions apply only when the user explicitly specifies another path.

```text
docs/qa/
├── README.md
├── test-plan.md
├── coverage.md
├── scenarios/
│   └── <feature-name>.md
└── history/
    ├── changes.md
    └── impact-analysis.md
```

| File | Required Content |
|---|---|
| `README.md` | Scope, artifact list, ID rules, how to reference undetermined items |
| `test-plan.md` | Purpose, scope, out-of-scope, assumptions, quality risks, levels, techniques, priorities, design completion criteria |
| `coverage.md` | Requirement/internal reference IDs, test viewpoints, case IDs, mapping status, reasons for uncovered items |
| `scenarios/*.md` | Scenarios, cases, preconditions, data, steps, expected results, priority, rationale |
| `history/changes.md` | Cases actually added, modified, or retired, and reasons |
| `history/impact-analysis.md` | Change summary, rationale, direct/indirect/regression impacts, undetermined impacts |

File names use lowercase kebab-case in principle. Do not unnecessarily rename existing files. Content defaults to the user's language, following project language conventions if any exist.

## 7. IDs and Traceability

- Scenario ID: `SC-<AREA>-NNN`, Case ID: `TC-<AREA>-NNN`. Example: `SC-AUTH-001`, `TC-AUTH-001`.
- Preserve existing IDs and do not reuse retired IDs. If the verification purpose changes to something else, assign a new ID.
- Use requirement IDs from the specification if available. Otherwise, issue `QA-REF-NNN` and record the original heading name, a short requirement summary, and necessary identifying context in `coverage.md`.
- **Do not create relative or absolute file path links to specifications or design documents.** Express relationships using stable requirement IDs, internal reference IDs, and content summaries.
- ID references within existing QA artifacts are allowed. Use IDs as primary keys so references do not break if files are moved.
- "Covered" in `coverage.md` means **coverage in test design**, not executed, passed, or code coverage.

## 8. Standard Template for Scenarios and Cases

```markdown
# Authentication Feature Tests

## Scenario SC-AUTH-001: Normal Login
- Target Requirement: FR-001
- Purpose: Verify login succeeds with valid credentials
- Test Level: Integration
- Priority: High
- Technique Used: Use Case Testing

### TC-AUTH-001: Login with a valid user
- Status: Confirmed
- Test Viewpoint: Normal
- Preconditions:
  - A valid user exists
  - User is logged out
- Test Data:
  - Email: valid@example.com (test dummy)
  - Password: Valid value configured in the test environment
- Steps:
  1. Open the login screen
  2. Enter credentials
  3. Execute login
- Expected Results:
  1. Authentication succeeds
  2. Navigates to the destination specified in the specification
  3. An authenticated session is established
- Notes: Change to "Needs clarification" if the transition destination is undefined
```

Use `設計確定` (`Confirmed`) / `要確認` (`Needs clarification`) / `廃止` (`Retired`) for case status. This is a design status, not an execution result. Map expected results to steps one-to-one whenever possible. If concrete values are undetermined, do not fill in unfounded values; make them confirmation items. Do not write confidential information or real user credentials as test data.

## 9. Tracking Specification Changes and Feature Additions

### 9.1 Change Detection
- Check specification/design change history, available Git diffs, and user-specified changes.
- When a pre-change baseline cannot be obtained, distinguish between identifiable diffs and unknown diffs.
- Do not treat Git implementation changes alone as the basis for a new specification.

### 9.2 Impact Classification
- **Direct**: Tests directly corresponding to the changed behavior
- **Indirect**: Indirect impact on shared logic, integrated features, or data
- **Regression**: Possibility that existing behavior breaks due to the change
- **Uncertain**: Items whose impact cannot be determined due to insufficient information

### 9.3 Update Rules
1. New features: Add new scenarios/cases and check integration with existing features.
2. Specification changes: Delta-update steps, data, and expected results of affected cases.
3. Design changes: Review interfaces, state transitions, failure handling, and integration viewpoints.
4. Bug fixes: Add regression cases to detect recurrence or reflect them in existing cases.
5. Feature deprecations: Mark cases as retired and record the retirement reason and ID in history. Do not delete without history.
6. Non-functional changes: Update evaluation conditions and expected criteria. Do not invent undetermined numbers.
7. Do not modify unrelated cases. Reuse existing cases if sufficient rather than adding new ones.
8. After updating, synchronize `coverage.md` and re-run self-review.

### 9.4 Minimum History Fields
`history/impact-analysis.md`: Change ID, change summary, rationale, Direct/Indirect/Regression/Uncertain, target IDs, recommended actions, unresolved items.

`history/changes.md`: Change ID, reason for change, added/updated/retired IDs, change summary, residual risks. Do not record changes that were not actually made.

## 10. Specification & Design Confirmation Items

- Record undefined input conditions, error behaviors, boundaries, states, performance criteria, permissions, etc., in the "Questions & Confirmations" section of `test-plan.md` using `QA-QNNN` format.
- Recommendations may be presented, but do not finalize them as specifications without an answer.
- Mark cases depending on undetermined items as `要確認` (`Needs clarification`), and do not treat provisional expected results as pass criteria.
- Improvement proposals for `mk-spec` / `mk-design` may be documented, but do not directly edit the source materials.
- Candidate tasks for `mk-master` may be listed in `test-plan.md`, but do not modify `mk-master` management files.

## 11. Self-Review and Design Completion Criteria

By default, check the following and fix any correctable defects found:

- Test design coverage for requirements and key risks is traceable
- Necessary viewpoints such as normal, error, boundary, and state transition are considered
- Test levels, techniques, and priorities have rationale
- Steps, preconditions, test data, and expected results are at an executable granularity
- Expected results can be judged objectively
- Case duplication is not unnecessarily high
- IDs, traceability matrix, and change history are consistent
- Undetermined items and residual risks are clearly stated

Completion means **design artifacts have been reviewed**; it does not mean quality assurance is achieved, test execution is complete, or defects are absent.

## 12. Integration with Other Skills

| Skill | Integration |
|---|---|
| `mk-spec` | Takes specifications as input; returns ambiguities and testability issues |
| `mk-design` | Takes design as input; reflects integration, state transition, and failure viewpoints |
| `mk-implement` | Provides QA artifacts for reference during implementation and test code creation |
| `mk-master` | Organizes unresolved items and candidate additional tasks for handoff |
| `mk-security-review` | References security viewpoint information; does not perform audits on its behalf |

Integration is performed in principle by **reading files and generating handoff information**; do not automatically edit other skills' artifacts.

## 13. Acceptance Criteria

- [ ] Required Markdown artifacts are created in `docs/qa/` for a new project.
- [ ] Scenarios and cases include preconditions, test data, steps, expected results, and priority.
- [ ] Even when specifications are ambiguous, creates what can be confirmed and clearly marks undetermined parts.
- [ ] Can maintain the traceability matrix with internal reference IDs even without requirement IDs.
- [ ] Analyzes direct, indirect, regression, and uncertain impacts upon specification changes.
- [ ] Considers new cases and impact on existing features when adding new features.
- [ ] Does not unnecessarily rewrite unchanged existing cases.
- [ ] Preserves case IDs and does not reuse retired IDs.
- [ ] `coverage.md`, `changes.md`, and `impact-analysis.md` are consistent with updates.
- [ ] Performs self-review and reports unresolved items and residual risks.
- [ ] Does not execute tests, builds, or applications, and does not generate test code.
- [ ] Does not generate file path links to specifications or design documents.

## 14. Decisions and Future Extensions

### Decisions (Q1–Q14)
- Q1: Create scenarios and concrete test cases
- Q2: Both functional and non-functional
- Q3: Analyze source code as needed
- Q4: Markdown-centric
- Q5: Proceed as far as possible while leaving open questions
- Q6: High / Medium / Low
- Q7: Delta updates as the baseline
- Q8: Handoff information only to `mk-master`
- Q9: Issue internal reference IDs if requirement IDs do not exist
- Q10: Usable at any development stage
- Q11: Perform self-review by default
- Q12: Granularity directly executable by humans
- Q13: Sufficient and minimal coverage on a risk basis
- Q14: Design concrete test data

### Future Extension Candidates (Out of Scope for This Version)
- Integration with a dedicated test execution skill
- Integration with a dedicated test automation code generation skill
- Export to external test management tools

## 15. Original Requirements

- Add a skill to the mk series that creates test designs and test scenarios for software quality.
- Name the skill `mk-qa`.
- Do not execute tests.
- Output artifacts to `docs/qa/`.
- Update existing test designs and scenarios in response to specification changes and feature additions.
- Adopt the recommended options presented for Q1–Q14.
