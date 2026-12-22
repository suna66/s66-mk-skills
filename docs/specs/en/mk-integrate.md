# mk-integrate Specification v1.0.0

- Status: Specification Finalized (Q1–Q7 Adopted)
- Target: MK DevTeam / GitHub Copilot, Antigravity, Claude Code
- Recommended Location: `docs/specs/mk-integrate.md` (in the MK DevTeam repository)

## Problem Statement

When 3–4 engineers or multiple AI agents develop in parallel, individual changes may be valid on their own, yet the following issues accumulate across the project as a whole:

- Duplicate implementations of identical or similar functionality and failure to utilize shared logic
- Coexistence of libraries with overlapping purposes, or custom implementations where existing libraries could be used
- Contradictions between design documents, ADRs, and implementations; layer violations; and inappropriate responsibilities or file placement
- Inconsistencies in terminology, naming, and documentation style, granularity, and placement
- The same issues being newly flagged repeatedly during periodic audits

`mk-review` handles individual diffs, `mk-verify` handles alignment from requirements to deliverables, and `mk-dependency-audit` handles dependency vulnerabilities, licenses, etc. Distinct from these, `mk-integrate` performs **periodic cross-project audits of structure, technology selection, and consistency of expression**.

## Requirements

### FR-001 Audit Scope and Categories

The following 7 categories are covered:

| Category ID | Category | Inspection Target |
| --- | --- | --- |
| INT-01 | Code Duplication | Copies, semantically similar logic, duplicated business rules |
| INT-02 | Design Consistency | Contradictions between designs or between ADRs and implementations, mismatched assumptions |
| INT-03 | Architecture | Dependency direction, layers, responsibilities, file placement |
| INT-04 | Naming & Expression | Terminology, naming, writing style, granularity, orthographic variations |
| INT-05 | Documentation | Duplicate descriptions, placement, scattered sources of truth, structure |
| INT-06 | Shared Components | Unused existing shared components, candidates for sharing, over-generalization |
| INT-07 | Libraries & Technology Selection | Similar dependencies, unused existing technologies, deviations from adoption policies |

### FR-002 Library Audit

1. Collect dependency definitions, lockfiles, import/require statements, and actual call sites.
2. Classify purposes focusing on direct dependencies and extract multiple libraries with the same responsibility as candidates. Refer to transitive dependencies only when necessary.
3. Detect custom implementations of functionality that can be achieved with existing libraries, internal shared modules, or standard APIs.
4. Compare actual usage against adoption policies explicitly stated in ADRs, designs, AGENTS.md, and rules.
5. Do not conclude a violation based on similarity alone; verify functional differences, sync/async behavior, execution environment, compatibility, migration cost, maintainability, and reasons for adoption.
6. Include technology usage status in the report distinguishing "Officially Adopted", "Primary Use", "Coexisting", and "Reason Unknown". Do not infer official adoption from usage count alone.
7. Do not access external registries by default. Hand off detailed checks of vulnerabilities, licenses, and upgrade candidates to `mk-dependency-audit`.

Target examples: `package.json`, various lockfiles, `pyproject.toml`, `requirements.txt`, `uv.lock`, `Cargo.toml`, `go.mod`, `pom.xml`, `build.gradle`, `*.csproj`, etc. Inspect only the languages and ecosystems that exist in the project.

### FR-003 Execution Modes

| Mode | Description | Cadence |
| --- | --- | --- |
| `incremental` (default) | Cross-check changes since the previous baseline along with related existing areas | Weekly |
| `full` | Audit the entire target repository | Monthly / Milestones |
| `scope` | Audit specified features, directories, or document groups | Ad hoc |

If there is no comparison baseline on the first run, confirm the target scope with the user before conducting a baseline audit. Do not automatically switch to a `full` audit of the entire repository. If the previous baseline is unknown, do not force it as a differential audit; propose `full` or `scope` instead. The skill itself does not run on a schedule; invoke it via CI or a scheduler if needed.

### FR-004 Evidence-Based Findings

Include the following in each finding:

- Stable finding ID (`INT-F001` format), category, severity (Critical/High/Medium/Low/Info), confidence
- Related files, lines, and document headings; comparison targets; occurrence conditions; evidence
- Reason why it is a problem, impact, possibility of intentional exception, unverified items
- Candidate remedies, option not to fix, recommended responsible skill

**Separate the discovery of duplication from the recommendation to share.** When sharing raises concerns about increased dependencies or broader change impact, do not casually recommend extraction into shared code.

### FR-005 Continuous Tracking of Findings

Use `findings.md` as the continuous ledger of findings and manage the following statuses:

- `New`: First detected
- `Existing`: Ongoing
- `Resolved`: Resolved with verified evidence
- `Reopened`: Recurred after resolution
- `Accepted`: Explicitly permitted exception
- `Unverified`: Could not be re-verified in this run

Maintain stable IDs and avoid registering duplicate entries for the same root cause. For `Accepted`, record the reason, scope of application, approver or approval record, approval date (if verifiable), and re-evaluation conditions, and re-evaluate when assumptions change. Do not treat `Unverified` as `Resolved`. Distinguish between detection results and human-confirmed statuses.

### FR-006 Outputs

```text
docs/integration/
  reports/
    INT-001.md
    INT-002.md
  findings.md
```

- `reports/INT-NNN.md`: Execution date/time, mode, target, comparison baseline, exclusions, methodology, technology usage status, findings by category, diff from previous run, prioritized findings, recommended handoffs, unverified items.
- `findings.md`: Stable ID, category, severity, status, first detected, last verified, evidence, related reports, acceptance reason, recommended responsible skill.
- Preserve reports as history and do not overwrite existing reports without authorization. Assign numbers after checking existing report numbers.
- `findings.md` is an audit ledger of issues, not the source of truth for tasks or progress.

### FR-007 Prohibition of Modifications and Handoffs

- The audit is read-only. Writes are limited to audit reports and the findings ledger.
- Do not modify code, specifications, designs, QA artifacts, ADRs, dependencies, or Git state.
- Fixes, task registration, and execution of other skills require explicit approval.
- Duplicate code / placement fixes: `mk-implement`
- Authoritative design SSOT (behavior, contracts, structure) / technology selection / sharing policies: `mk-design`
- Upstream requirement clarification / unresolved requirement alignment: `mk-spec` (shared domain terms in `GLOSSARY.md`)
- Test scenarios: `mk-qa`
- Defect investigation: `mk-fix`
- Task management: `mk-master`
- Vulnerabilities / licenses / upgrades: `mk-dependency-audit`
- Security boundaries / configuration concerns: `mk-security-review`

### FR-008 Audit Scope and Efficiency

- The precedence for exclusion scope is **Explicit user specification > Project settings/rules > Default exclusions**. When a higher-precedence specification exists, follow it and record the targets and exclusions in the report.
- Exclude `node_modules/`, build artifacts, caches, external vendor code, and binaries by default.
- Auto-generated code is excluded in principle, though it may be referenced when contract mismatches with handwritten code are involved.
- Even in `incremental` mode, do not limit inspection strictly to changed files; compare against existing shared logic, related designs, and libraries in use.
- In large repositories, explicitly state the analyzed targets, sampling, and unverified areas, and never falsely claim full coverage.

### NFR-001 Quality and Safety

- Suppress false positives and allow duplication or coexistence that is justified by design.
- When there is no basis for judgment, report as an investigation candidate rather than a confirmed violation.
- When the precedence among sources of truth is unclear, do not arbitrarily establish a new technical standard.
- Do not copy secrets or credentials into reports.
- Base the audit on local static analysis, and do not perform external communication, installations, or test execution by default.

### Acceptance Criteria

- [ ] Can audit while distinguishing all 7 categories.
- [ ] Can extract direct dependency libraries with the same purpose and their usage sites with evidence.
- [ ] Can present custom implementations that do not use existing libraries or shared modules as candidates.
- [ ] Can distinguish intentional library coexistence from unexplained coexistence.
- [ ] Can explicitly state the target and comparison baseline in each mode: full/incremental/scope.
- [ ] Maintains finding IDs continuously and does not confuse Accepted/Unverified/Resolved.
- [ ] Performs no modifications and can propose handoffs to appropriate skills.
- [ ] Separates the report and the ledger as sources of truth and preserves history.
- [ ] Can report unanalyzed areas and potential false positives.

## Key Points

### Audit Procedure

1. Read AGENTS.md, rules, ADRs, specifications, designs, dependencies, and code to understand adoption policies.
2. Confirm the target, comparison baseline, exclusions, and previous findings.
3. Conduct a cross-cutting analysis across the 7 perspectives: duplication, design contradictions, placement, expression, document structure, sharing, and libraries.
4. Substantiate candidates with actual usage sites, adoption reasons, and exception records.
5. Evaluate severity and confidence, and cross-reference against previous findings.
6. Create a new report and update the continuous ledger.
7. Present target skills for action and required approvals.

### Finding Example

`INT-F007` (INT-07 / Medium): `date-fns` and `dayjs` are both used for the same purpose of date formatting. If `date-fns` is officially adopted in the design, verify whether `dayjs`-specific features are needed and assess migration cost before considering unification. Hand off design decisions to `mk-design` and approved implementation changes to `mk-implement`. Do not conclude a violation solely from the presence of both.

## Notes

- `mk-integrate` is not primarily intended for executing merges or integrating PRs. Future cross-PR consistency checks can be handled within the scope of this cross-cutting audit.
- Distinguish between "unifying notation" and "unifying semantics". Do not merge distinct domain concepts into a single term.
- Do not newly insert file path links between existing specifications and designs. Judge correspondence by requirement IDs, headings, and content.
- Static audits do not guarantee runtime correctness.
- Periodic execution requires an external trigger mechanism; the Skill itself does not manage scheduling.
- Distinguish diffs from ongoing statuses so reports do not bloat from re-detecting the same findings.

## Questions & Confirmations

The following are adopted decisions:

- [x] Q1. Audit primarily direct dependencies, referencing transitive dependencies only when necessary.
- [x] Q2. Prioritize approved designs, ADRs, and rules—not usage count—when deciding library unification.
- [x] Q3. Do not permanently exclude `Accepted` items; re-evaluate them when assumptions or scope of application change.
- [x] Q4. Separate audit reports from the continuous ledger (`findings.md`).
- [x] Q5. On the first run, confirm the target scope before conducting a baseline audit. Do not automatically switch to `full`.
- [x] Q6. Store the reason, scope of application, approver or approval record, and re-evaluation conditions for `Accepted` items.
- [x] Q7. Set exclusion precedence to: explicit user specification > project settings/rules > default exclusions.

## Original Request

> When 3–4 people develop in parallel, similar code, inconsistencies between design and implementation, and errors in document consistency or placement occur, so I want to run `mk-integrate` periodically to detect them. I want to leave fixes to specialized skills such as `mk-design` and `mk-implement`. Furthermore, I want to extract cases where a similar library is used instead of an existing one, as well as custom implementations that do not use existing libraries.
