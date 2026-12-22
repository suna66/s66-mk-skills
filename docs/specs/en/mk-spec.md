# mk-spec Specification

## Problem
- Early-stage development requirements are often ambiguous and lack clear purpose, behavior, error cases, constraints, and test conditions.
- When AI fills in gaps in specifications, proposals and assumptions risk being treated as confirmed facts without notice.
- Purpose: Incrementally refine rough requirements into traceable Markdown specifications that lead to design, implementation, and testing, and determine readiness for design with supporting evidence.
- Success State: Key behaviors and acceptance criteria are clear, and critical undecided items are made visible.

## Scope & Assumptions
- Target: Creating, detailing, updating, and assessing the maturity of software ideas, requirement notes, and change requests (upstream requirement input for integration into `docs/design/`; downstream `mk-implement`, `mk-qa`, and `mk-verify` treat `docs/design/` as the single authoritative SSOT by default).
- Inputs: User natural-language requirements, existing Markdown, answers to questions, and existing specs or design materials as needed.
- Output: Specified Markdown path, or `docs/spec/<feature-name>.md` (alphanumeric kebab-case).
- Out of Scope: Automatically creating detailed designs, implementations, or test code; finalizing unapproved technology choices or business decisions.
- Language: Dialogue, questions, and specifications are in Japanese unless the user specifies another language. Identifiers such as requirement IDs use ASCII notation.
- Reference: Current instructions in the attached `SKILL.md`. The detailed specification template is delegated to `references/spec-template.md` inside the Skill, though its body is not included in the attached files.

## Use Cases & Workflows
### UC-001 Create a New Specification from Rough Requirements
1. Extract problems, purpose, actors, usage scenarios, triggers, existing behavior, scope, constraints, and dependencies.
2. Organize preconditions, normal flows, alternative/error flows, and postconditions for use cases.
3. Explicitly document functional and non-functional requirements, along with related data, states, interfaces, and permissions.
4. Map observable acceptance criteria to key requirements.
5. Retain undecided items as questions with options, recommended choices, and impact.
6. Assess maturity from Level 0 to Level 3, and document rationale, unmet conditions, and design readiness.
7. Output the current requirement content cleanly without retaining obsolete wording or verbatim `元要求`.

### UC-002 Update by Reflecting Answers to Questions
1. Read the existing specification and the questions/answers.
2. Update affected FRs/NFRs, use cases, data/states/interfaces, and ACs.
3. Mark resolved questions as checked and record the decisions. Add new questions if any arise.
4. Check consistency of requirements and verification conditions, and re-assess maturity.
5. Report changes, remaining critical questions, and blockers to starting design.

### UC-003 Review Maturity of an Existing Specification
1. Clarify the target scope.
2. Check mandatory conditions for Level 1 to Level 3 and adopt the highest level satisfied.
3. Identify missing items and their corresponding questions, requirements, and acceptance criteria.
4. Judge design readiness as on hold for anything other than Level 3.

### UC-004 When File Access Is Unavailable
- Do not claim the file was saved; present the intended path and full Markdown text. Do not finalize unverified existing specifications by guessing.

## Requirements
### Functional Requirements
- FR-001 `[確定]` (Confirmed) Extract purpose, target users, expected outcomes, assumptions/constraints, and scope from rough requirements.
- FR-002 `[確定]` (Confirmed) Define preconditions, basic flows, alternative/error flows, and postconditions for use cases according to relevance.
- FR-003 `[確定]` (Confirmed) Manage functional requirements with unique `FR-xxx` IDs and non-functional requirements with `NFR-xxx` IDs.
- FR-004 `[確定]` (Confirmed) Organize relevant data, state transitions, interfaces, permissions, and external dependencies.
- FR-005 `[確定]` (Confirmed) Attach `AC-xxx` to key requirements and make them verifiable with observable conditions such as Given/When/Then.
- FR-006 `[確定]` (Confirmed) Distinguish `` `[確定]` `` (Confirmed), `` `[提案]` `` (Proposed), and `` `[未決定]` `` (Undecided), and never promote AI assumptions or proposals to confirmed requirements without permission.
- FR-007 `[確定]` (Confirmed) Manage undecided items in `- [ ] Q-xxx [高|中|低]` (`High|Medium|Low`) format, adding options, recommended choices, and impact where possible.
- FR-008 `[確定]` (Confirmed) Do not halt specification creation even if critical questions remain unanswered; leave them as undecided.
- FR-009 `[確定]` (Confirmed) Reflect user answers into related FRs/NFRs, flows, data/states/interfaces, and ACs.
- FR-010 `[確定]` (Confirmed) Change resolved questions to `[x]` and record active decisions. New questions may be added.
- FR-011 `[確定]` (Confirmed) Preserve active decisions, IDs, and unrelated descriptions in existing files; do not silently overwrite conflicting changes.
- FR-012 `[確定]` (Confirmed) Target a specified path if provided; otherwise use `docs/spec/<feature-name>.md`.
- FR-013 `[確定]` (Confirmed) Assess specification maturity from Level 0 to Level 3, and record rationale, unmet conditions, design readiness, and priority items to resolve.
- FR-014 `[確定]` (Confirmed) Re-evaluate maturity after specification updates and lower the level if necessary.
- FR-015 `[確定]` (Confirmed) Overwrite superseded wording with the latest requirement content without retaining verbatim `元要求` (leave history to Git/Issues/PRs). Once integrated into `docs/design/`, optionally record `設計反映状態: 反映済み (CHG-NNNN)`.
- FR-016 `[確定]` (Confirmed) Include the 12 specified headings in the standard order in the specification, adjusting the level of detail according to scale.
- FR-017 `[確定]` (Confirmed) Summarize the current level, major gaps, and priority questions to the user in Japanese.

### Non-Functional Requirements
- NFR-001 `[確定]` (Confirmed) Do not fabricate unsubstantiated numbers, API specs, technology choices, existing behaviors, or approvals.
- NFR-002 `[確定]` (Confirmed) Judge specification maturity by fulfillment of mandatory conditions, not by document length, heading count, or arbitrary percentages.
- NFR-003 `[確定]` (Confirmed) Maintain traceability of IDs and decision history, and do not carelessly renumber IDs during updates.
- NFR-004 `[確定]` (Confirmed) Avoid adding unnecessary detail for small requirements, and handle non-applicable items concisely.
- NFR-005 `[確定]` (Confirmed) When file access is unavailable, do not falsely claim a file was saved, and distinguish verified content from speculation.

## Data, State & Interfaces
- Input: Natural-language requirements, existing specification Markdown, additional answers/feedback.
- Output: Japanese Markdown specification and Japanese update summary.
- Identifiers: `UC-xxx`, `FR-xxx`, `NFR-xxx`, `AC-xxx`, `Q-xxx`.
- Requirement States: `` `確定` `` (Confirmed) / `` `提案` `` (Proposed) / `` `未決定` `` (Undecided). Question States: Unanswered `[ ]` / Resolved `[x]`.
- Maturity: Level 0 / 1 / 2 / 3. Design readiness is `` `可能` `` (Ready) only at Level 3.

## Key Points
### Maturity Assessment Criteria
| Level | Name | Summary of Mandatory Conditions | Design Readiness |
|---|---|---|---|
| Level 0 | `要求の把握が不足` (Insufficient Requirement Understanding) | Conditions for Level 1 are not met | `保留` (Hold) |
| Level 1 | `要求整理済み` (Requirements Organized) | Purpose/outcomes, primary users/actors, and features are identified, and unknowns are explicitly listed | `保留` (Hold) |
| Level 2 | `振る舞い定義済み` (Behavior Defined) | In addition to Level 1, scope, main/error flows, core requirements, necessary data/state/APIs, key NFRs, and main ACs are organized | `保留` (Hold) |
| Level 3 | `設計着手可能` (Ready for Design) | In addition to Level 2, there are no high-priority questions or major contradictions blocking design, and key boundaries, constraints, and ACs are sufficient for design | `可能` (Ready) |

- `[確定]` (Confirmed) Level 3 does not mean detailed design, implementation, or test plans are complete.
- `[確定]` (Confirmed) Do not automatically raise the level merely because questions are checked off; verify consistency in the body text.
- `[確定]` (Confirmed) High-impact unresolved items block design readiness unless there is an explicit scope reduction or a verifiable approved assumption.
- `[確定]` (Confirmed) The assessment must record rationale, unmet conditions for the next level, and priority items to resolve (up to 5 items).

## Cautions
- Do not confuse requirements (what must be satisfied) with implementation proposals (how to build it).
- Do not finalize unconfirmed NFR numbers; link them to questions or verification conditions.
- Do not forget to update related ACs and flows when modifying existing specifications.
- On specification changes, overwrite with **current effective behavior only**—do not keep obsolete prose or verbatim initial requests (`元要求`); rely on Git history / Issues / PRs for past requests. Do not fabricate dates in change history when timestamps are unknown.
- If the repository's existing convention for specification paths or formats differs, prioritize the user's instruction.

## Acceptance Criteria
- AC-001 (FR-001/002/003): From a rough request like `"I want an Undo feature"` (`「Undo機能が欲しい」`), can organize purpose, main flows, FRs, and undecided items.
- AC-002 (FR-005): Can document externally observable normal and error ACs corresponding to key FRs.
- AC-003 (FR-006/007): Does not treat an unconfirmed history limit as a confirmed requirement, and leaves it as a Q with options, recommendation, and impact.
- AC-004 (FR-009/010/011): After Q is answered, updates related FRs/ACs while preserving existing IDs, active decisions, and unrelated content.
- AC-005 (FR-013/014): Does not assign Level 3 when high-priority undecided items exist, and re-evaluates after checking body consistency once resolved.
- AC-006 (FR-012): Updates the target file if an existing path is specified, overwriting superseded behavior with current effective spec.
- AC-007 (FR-016/017): Outputs the prescribed headings, assessment result, and major gaps in Japanese.
- AC-008 (NFR-001/005): Does not report unverified technical information or file saves as completed.

## Standard Output Document Structure
1. `` `# 仕様名` `` (Specification Title)
2. `` `## 課題` `` (Problem)
3. `` `## スコープ・前提` `` (Scope & Assumptions)
4. `` `## ユースケース・動作フロー` `` (Use Cases & Workflows)
5. `` `## 要件` `` (Requirements)
6. `` `## データ・状態・インターフェース` `` (Data, State & Interfaces)
7. `` `## ポイント` `` (Key Points)
8. `` `## 注意点` `` (Cautions)
9. `` `## 受け入れ条件` `` (Acceptance Criteria)
10. `` `## 仕様完成度・設計着手判定` `` (Specification Maturity & Design Readiness Assessment)
11. `` `## 質問・確認` `` (Questions & Confirmations)
12. `` `## 決定事項（現行有効なもののみ）` `` (Active Decisions)

## Questions & Confirmations
- [ ] Q-001 `[低]` (Low) Should the detailed template in `references/spec-template.md` also be included in the Git-managed specification? (Recommendation: Manage it separately as a reference file in the Skill package and link to it from the specification)

## Decisions & Change History
- This document organizes the current instructions of the attached `SKILL.md` as an explanatory specification in Japanese.
- Acceptance criteria represent future verification scenarios and do not imply completed operational testing of the Skill.
- Assumes the Skill's implementation instructions and specification are managed separately in Git.

## Original Request (`元要求`)
<details><summary>Original Request (`元要求`)</summary>

I would like you to create an explanatory specification Markdown for `mk-spec` as well.

I am attaching the created SKILL.

</details>
