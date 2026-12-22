# mk-implement Specification v0.2.0

- Status: Core policy finalized; pre-Skill implementation
- Target: GitHub Copilot / Google Antigravity / Claude Code
- Internal Skill instruction language: English
- Specification language: Japanese

## 1. Purpose
Based on `mk-spec` specifications and `mk-design` design documents, create, modify, and verify code using the standard implementation capabilities of an existing Coding Agent. Do not build a custom code-generation engine. Suppress out-of-design feature additions, unrelated changes, and unilateral major design changes.

## 2. Core Principles
- Comply with project rules in `AGENTS.md`.
- Use specifications and design documents as the basis for implementation; do not silently interpret contradictions.
- Leave minor decisions such as internal function splitting and variable naming to the Agent.
- Confirm major decisions such as public APIs, data compatibility, authentication/authorization, and architecture.
- Use Git as the source of truth for implementation history and completion status; do not create a separate progress ledger.
- The Skill does not assume the existence of an agent-specific `/implement` command.

## 3. Supported Environments & Placement
Use the Agent Skills format commonly supported across GitHub Copilot, Google Antigravity, and Claude Code as the baseline. Recommended placement is each agent's skill directory (e.g., `.github/skills/mk-implement/`, `.agents/skills/mk-implement/`, `.claude/skills/mk-implement/`). Check agent-specific feature differences in the target environment, and ensure the Skill still operates via standard file operations and test execution even when agent-specific features are unavailable.

## 4. Division of Responsibilities with Other Skills
| Skill | Responsibility |
|---|---|
| mk-spec | Specification definition; organizing requirements and undecided items |
| mk-design | Design documents, design change history, CHG-ID, implementation reference information |
| mk-agents | AGENTS.md and development conventions |
| mk-qa | Test strategy, scenarios, and test case design (does not generate test code) |
| mk-implement | Implementation, change scope management, testing, design consistency verification |
| mk-project-audit | Project structure, sensitive information, and Git management audit |
| mk-dependency-audit | Dependency libraries, licenses, and vulnerability audit |
| mk-security-review | Specialized security review |

Suggest using audit Skills when needed; do not require automatic comprehensive audits unless explicitly requested.

## 5. Inputs and Reference Priority
Inputs: user instructions, `AGENTS.md`, active `docs/design/**/*.md` (the single authoritative SSOT for behavior, contracts, AC, architecture, data models, and active ADRs), `docs/qa/**/*.md` if present (for test design reference), existing code/configuration/tests, and Git history. When a CHG-ID is explicitly specified, open its `docs/design/history/*.md` record first and read only the affected `DES-*`/files listed there (skip unspecified past `history/*.md`, `Superseded` ADRs, and `docs/spec/**/*.md` by default; fall back to `docs/spec/` only when no design exists yet or explicitly requested).

Organize references in the order "User instructions → Project rules → Specifications → Design → Existing code", though this is not a simple override hierarchy. When contradictions arise, present the evidence and impact and ask for confirmation. Minor fixes without a design document are permitted, while design is recommended for large-scale changes.

## 6. Implementation Modes
### 6.1 New Implementation
Inspect the project, read specifications and design documents, create the required code and tests, and verify them.

### 6.2 Design Change Implementation by CHG-ID
1. Identify the CHG-ID from history files in `docs/design/history/*.md`.
2. Check the related DES-IDs, design document paths, and specification references.
3. Analyze direct and indirect code impacts and dependencies.
4. Implement on a per-CHG-ID basis in principle, and perform partial implementation if necessary. Clearly state any unimplemented scope.
5. Verify and report the change ID, modified files, and verification results.

### 6.3 Bug Fixes in Existing Code
Perform reproduction and root-cause analysis, check related specifications/design, apply minimal fixes, and run regression tests. If a design change is required, hand back to `mk-design`.

## 7. Pre-Implementation Decisions
- Implement small, clear changes without waiting for approval.
- For large-scale changes, present the change targets, impact scope, and approach to obtain approval.
- Confirm breaking changes, major design changes, and operations with data-loss risk regardless of scale.
- Classify changes into Required / Related / Optional / Out of Scope, and do not implement Optional changes in principle.

## 8. Implementation Rules
- Respect `AGENTS.md` and existing naming, structural, and testing conventions.
- Adhere to inputs/outputs, errors, states, boundary conditions, and compatibility described in the design.
- Avoid unrelated refactoring or adding dependencies.
- Make reasonable internal implementation decisions autonomously, and confirm major design decisions.
- Do not overwrite or discard uncommitted user changes.
- Record and report discrepancies among specifications, design, and code; do not modify design documents without authorization.

## 9. Testing & Verification
Automatically create necessary tests. Prioritize existing frameworks; if designed test cases (`TC-`) exist in `docs/qa/`, use them as input to expand into automated tests covering normal cases, error cases, boundary conditions, state transitions, and regressions (do not edit `docs/qa/` files themselves from `mk-implement`). Depending on the tech stack, run build, type check, lint, and unit/integration tests. Also verify consistency with the design.

If existing tests are failing, investigate whether the failures are caused by the current changes. If unrelated, only report them and do not make broad unsolicited fixes. Mark checks that cannot be run as "Not executed" with the reason, and do not treat them as passing. Do not delete required checks just to make tests pass.

## 10. Git Integration
- Read operations such as `git status`, `git diff`, `git log`, and `git show` may be used.
- Perform commits only when explicitly instructed by the user. Do not automatically run push or destructive operations.
- Including a change ID such as `[CHG-0002]` in commits/PRs is recommended.
- Do not create a custom Markdown ledger for implementation history or completion status. `docs/design/history/*.md` is handoff context for design changes, not a source of truth for progress (even if a legacy `pending.md` exists, do not update it as a completion flag).

## 11. Errors & Undecided Items
Stop the affected part and ask for confirmation when encountering major specification/design contradictions, breaking changes to public contracts, authentication method changes, data-loss risks, or significant expansion of implementation scope. Independent work may continue. Include the problem, reference sources, options, recommended option, and impact of not deciding in questions. Minor design gaps may be resolved with reasonable judgment, but report the outcome.

## 12. Output & Reporting
In addition to code and test changes, include the following in the final report to the user:
- Implementation target and CHG-ID (if any)
- Summary of implementation and modified files
- Corresponding specification and design IDs
- Execution results of build/type check/lint/tests and reasons for any unexecuted checks
- Discrepancies with the design, remaining issues, and scope of any partial implementation
- Whether Git operations were performed (commit hash if committed)

Do not create dedicated history files for reporting by default.

## 13. Proposed Skill Structure
```text
mk-implement/
  SKILL.md
  agents/ui_metadata.yaml
  references/
    design-integration.md
    implementation-workflow.md
    implementation-rules.md
    verification.md
    git-integration.md
    error-handling.md
  assets/templates/
    implementation-result.md
```
Dedicated scripts are not required in the initial version.

## 14. Acceptance Criteria
- [ ] Can be used as a common implementation procedure across GitHub Copilot, Antigravity, and Claude Code.
- [ ] References `AGENTS.md`, specifications, and design documents as needed.
- [ ] Can trace design IDs and related files from a CHG-ID.
- [ ] Implements small changes autonomously and obtains approval for large or major changes.
- [ ] Suppresses features not in the design and unrelated changes.
- [ ] Creates necessary tests and accurately reports verification results.
- [ ] Investigates the relevance of existing test failures.
- [ ] Confirms major design issues rather than resolving them unilaterally.
- [ ] Does not commit to Git without explicit instruction.
- [ ] Does not duplicate management of implementation history or completion status outside Git.
- [ ] Suggests audit Skills when needed.

## 15. Confirmed Decisions
- Q1 B: Automatically implement small changes; present approach for large changes
- Q2 B: Automatically create necessary tests
- Q3 B: When no design document exists, small fixes are allowed; design is recommended for large changes
- Q4 B: Use reasonable judgment for minor design gaps; confirm major issues
- Q5 B: Git commit only upon user instruction
- Q6 B: Implement per CHG-ID in principle, with partial implementation if needed
- Q7 B: Investigate whether existing test failures are related to changes; report if unrelated
- Q8 B: Suggest using audit Skills when needed

## 16. Usage Examples
- "Implement CHG-0002 using mk-implement"
- "Perform a new implementation following the design document using mk-implement"
- "Fix the login bug and run regression tests using mk-implement"
