# mk-verify Specification

- Version: 1.0
- Status: Initial Release
- Target: mk series used with GitHub Copilot / Antigravity CLI

## 1. Purpose
Verify traceability, coverage, and consistency across specifications, designs, implementations, QA, ADRs, and tasks from static evidence, making missing artifacts, contradictions, and missed updates accompanying changes visible.

## 2. Responsibilities and Out of Scope
### Scope
- Mapping requirements and acceptance criteria to designs, code, QA, and tasks
- Checking evidence of implementation and test scenarios for requirements
- Detecting contradictions, omissions, staleness, and ambiguity across artifacts
- Pointing out locations requiring updates due to changes
- Creating traceability matrices and action proposals

### Out of Scope
- Detailed code quality reviews (mk-review)
- Designing new test scenarios (mk-qa)
- Executing tests, builds, or deployments
- Automatically modifying specifications, designs, code, or tasks
- Specialized security audits or dependency audits

## 3. Inputs
- Optional: Feature name, design/requirement ID, change scope, target files for verification, comparison baseline, output destination.
- References: Authoritative `docs/design/` (`DES-*`, preserved `FR-*`/`AC-*`, active ADRs), `docs/qa/`, source and tests, `tasks/` or existing `issues/`, AGENTS.md. Inspect `docs/spec/` only when explicitly checking design-integration gaps or when no `docs/design/` exists yet.
- When target is unspecified, prioritize related changed artifacts. If the scope is large and cannot be narrowed, ask the user.
- Specifications and designs do not assume mutual file-path links. Map them using IDs, feature names, and content.

## 4. Processing Flow
1. Organize target features, Git baseline, available artifacts, and source-of-truth precedence.
2. Extract requirements and acceptance criteria, assigning existing IDs or temporary IDs within the report.
3. Map each requirement to evidence in design, ADRs, implementation, QA, and tasks.
4. Classify missing mappings, content contradictions, outdated descriptions, and undetermined items.
5. Investigate missed updates in artifacts related to changed locations.
6. Evaluate evidence strength and impact, and create the matrix and findings.
7. Propose handoffs to appropriate responsible mk skills. Do not perform modifications.

## 5. Judgment Criteria
- Aligned (static): Static evidence matches. Does not guarantee runtime behavior.
- Mismatch: Direct contradiction between artifacts.
- Missing evidence: Evidence for required mapping cannot be confirmed.
- Ambiguous: Requirement interpretation or source of truth is unclear.
- Stale: Confirmed to be outdated from change history, etc.
- Not applicable: Reasonable grounds exist for being out of scope.

Evidence strength is Direct / Indirect / Unverified. Severity is Critical / High / Medium / Low, and confidence is tracked as a separate field. Do not count unverified items as passes.

## 6. Traceability
Matrix columns:
- Requirement ID
- Requirement / Acceptance Criteria
- Design / ADR Evidence
- Implementation Evidence
- QA Evidence
- Task Status / Evidence
- Judgment
- Evidence Strength

Attach repository-relative paths and line numbers or document headings to each row whenever possible. Do not add mutual links to original specification or design documents. Calculate coverage only when the applicable denominator can be determined, and note unknown counts separately.

## 7. Artifacts
- Storage location: `docs/verify/VER-NNN.md`. Use date/time when sequential numbering is not possible.
- Do not overwrite existing files.
- Language: Defaults to the user's language (preserve identifiers and code names as-is).

### Report Structure
1. Target, comparison baseline, referenced evidence, and note that this is static verification
2. Summary and judgment status
3. Traceability matrix
4. Findings (ID, status, severity, confidence, evidence, expected/actual/impact/proposed action)
5. Unresolved questions
6. Recommended Handoffs
7. Limitations and unconfirmed items

## 8. Boundaries with Other Skills
- mk-review: Quality evaluation of code and design changes themselves
- mk-spec: Modifying requirements and acceptance criteria
- mk-design: Modifying designs and ADRs
- mk-qa: Updating test designs and regression scenarios
- mk-tester: Executing existing `mk-qa` cases against running Web/APIs and summarizing (`docs/qa/executions/<run-id>/report.md`)
- mk-implement: Modifying and executing implementation and test code
- mk-master: Registering tasks and managing dependencies
- mk-fix: Investigating root causes of defects

## 9. Safety and Change Management
- Verification is read-only. Only verification reports may be created.
- If the source of truth between artifacts is unclear, do not arbitrarily treat one as authoritative.
- Do not confuse lack of evidence with functional defects.
- Propose fixes or task additions and obtain approval before execution.
- Do not add fixed file-path links between specification and design documents.

## 10. Acceptance Criteria
- [ ] Every target requirement has a trace row or a reason why it cannot be traced
- [ ] Can verify mappings across specifications, designs, implementation, QA, and tasks
- [ ] Distinguishes between contradictions, missing evidence, ambiguity, and staleness
- [ ] Each finding has concrete evidence and a target for action
- [ ] Does not represent unverified items as verified
- [ ] Does not run execution tests and explicitly states the scope of static consistency
- [ ] Does not modify original artifacts
- [ ] Adheres to the loose-coupling policy between specifications and designs
- [ ] Can save non-duplicating reports in `docs/verify/`

## 11. Initial Release Decisions
- [x] Prioritize verification of changed scope
- [x] Limit to checking static consistency and traceability
- [x] Output destination is `docs/verify/`
- [x] Direct file-path links between specifications and designs are not required
- [x] Artifact modifications are handed off to responsible skills
