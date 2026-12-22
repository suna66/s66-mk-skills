# mk-review Specification

- Version: 1.0
- Status: Initial Release
- Target: mk series used with GitHub Copilot / Antigravity CLI

## 1. Purpose
Review Git diffs, PRs, source code, and technical designs from a third-party perspective, reporting concrete defects and improvements caused by changes with supporting evidence. Separate this from implementation and test execution to support quality assurance of AI-generated code.

## 2. Responsibilities and Out of Scope
### Scope
- Reviewing the Git working tree including staged / unstaged / untracked files
- Reviewing specified files, commits, branch diffs, PRs, and design documents
- Checking correctness, security, reliability, performance, maintainability, design conformance, and test perspectives
- Classifying findings by severity and confidence, and presenting reproduction conditions, impact, and remediation proposals
- Saving review reports and proposing handoffs to other skills

### Out of Scope
- Modifying source code, tests, specifications, or designs
- Modifying Git state, committing, installing dependencies, or deploying
- Executing tests or applications in principle
- Comprehensive dependency, security, or project audits
- Exhaustive traceability checks from specifications through implementation and QA (handled by mk-verify)

## 3. Inputs
- Required: Review request. If no target is specified, defaults to current Git changes.
- Optional: Base branch, commit, files, PR, specification, design document, specific perspectives to check, and output destination.
- References: AGENTS.md, repository rules, related specifications/designs, target code and tests.
- If the target is unclear and no Git diff exists, ask the user to specify the target.

## 4. Processing Flow
1. Determine the review target and comparison baseline. Consider `merge-base` for PRs/branches.
2. Check staged and unstaged diffs and untracked files. Explicitly state any excluded scope.
3. Understand the intent of changes, related requirements, design decisions, and existing rules.
4. Trace callers, consumers, and tests directly related to changed lines.
5. Select and evaluate relevant quality perspectives.
6. Back findings with evidence and consolidate duplicates. Separate inferences into questions / unconfirmed risks.
7. Report in order of severity, showing unverified items and recommended actions.
8. If fixes are needed, propose the responsible mk skill. Do not make automatic changes.

## 5. Finding Criteria
- Critical: Imminent risks such as severe information leakage or destructive data loss.
- High: Failure of critical features, serious consistency/availability issues, etc. Should generally be addressed before merge.
- Medium: Defects occurring under realistic conditions, or significant maintainability/reliability issues.
- Low: Defects or improvements with limited impact.
- Info: Optional suggestions or supplementary notes.

Attach an ID, location (`path:line` or document heading), occurrence conditions, evidence, impact, recommended fix, and confidence level to each finding. Distinguish pre-existing issues from change-induced issues.

## 6. Artifacts
- Default: Return findings inline in chat / PR comment without creating a file under `docs/review/`.
- Opt-in save: Write `docs/review/REV-NNN.md` only when explicitly requested by the user. Use date/time if sequential numbering is not possible.
- Do not overwrite existing files.
- Language: Defaults to the user's language (Japanese when requested in Japanese).

### Report Structure
1. Target, comparison baseline, review scope, reference materials, and verifications performed
2. Summary (counts by severity, key risks)
3. Findings list (ID, severity, confidence, evidence, impact, proposed action)
4. Questions and unconfirmed risks
5. Recommended Handoffs and actions requiring approval
6. Limitations and unconfirmed scope

## 7. Boundaries with Other Skills
- mk-fix: Root cause investigation and fix planning for defects
- mk-implement: Approved fixes and test execution
- mk-design / mk-spec: Design and requirement modifications
- mk-qa: Designing regression test scenarios
- mk-tester: Executing existing `mk-qa` cases against running Web/APIs and summarizing (`docs/qa/executions/<run-id>/report.md`)
- mk-master: Registering and managing follow-up tasks
- mk-verify: Checking consistency and traceability across multiple artifacts
- mk-integrate: Project-wide cross-cutting consistency, duplicate code, and duplicate library audits
- mk-security-review, etc.: Specialized audits

## 8. Safety and Change Management
- Read-only in principle. Only review reports may be created.
- Obtain prior approval for operations with side effects such as running tests.
- Do not copy secret values into reports.
- Do not update other skills' artifacts without authorization.
- Do not treat items without evidence as confirmed defects.

## 9. Acceptance Criteria
- [ ] Can review Git diffs and specified targets
- [ ] Does not miss staged / unstaged / untracked files
- [ ] Every confirmed finding has evidence, location, impact, and a fix proposal
- [ ] Distinguishes between severity and confidence
- [ ] Explicitly states unconfirmed items and unexecuted tests
- [ ] Does not modify code or Git state
- [ ] Can save reports without duplication
- [ ] Limits handoffs to other skills to proposals

## 10. Initial Release Decisions
- [x] Prioritize current Git changes when review target is unspecified
- [x] Read-only in principle
- [x] Do not run tests by default
- [x] Inline output by default; save under `docs/review/` only when explicitly requested
- [x] Five-level scale: Critical / High / Medium / Low / Info
- [x] Separate change implementation into mk-implement
