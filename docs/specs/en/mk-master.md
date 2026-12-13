# mk-master Design Specification

- Version: 0.2.0
- Status: Design Proposal for Skill Implementation (Reflecting Q1–Q12 Policies)
- Skill instructions: English
- Project documents and conversation: User's preferred language (keep `backlog.md` metadata field keys, enum values, and `### Description` heading in English for validation script compatibility)
- Intended agents: GitHub Copilot / Google Antigravity

## 1. Purpose and Positioning
`mk-master` is a lightweight AI project manager that manages project requests, changes, issues, tasks, dependencies, priorities, pending decisions, and work handoffs in Markdown. It does not enforce strict Scrum ceremonies or sprints; instead, it supports Kanban-style continuous management and retrospectives as needed.

### Main Use Cases
- "What is the current status?" "What do you recommend doing next?"
- "I want to add opacity to layers. Register a task."
- "What should be checked for the CHG-0005 change?"
- "TASK-0007 is complete. Review related tasks."
- "That's all for today. Hand off to the next session."

### Core Principles
1. The source of truth for tasks is Markdown in the repository. The source of truth for implementation history is Git.
2. Execute explicit user instructions for additions and changes. Propose derived tasks discovered by AI and register them only after approval.
3. AI recommends priorities with rationale, and the user makes official priority changes.
4. Confirm task completion using acceptance criteria and evidence. Do not consider a Git commit alone as completion.
5. Do not duplicate sources of truth. Keep specifications in `docs/spec/`, designs in `docs/design/`, and implementation history in Git.
6. Do not over-fragment tasks. Do not increase project management overhead.

## 2. Storage Location and Initialization
### 2.1 Recommended Layout
**Use `tasks/` at the repository root as the standard storage location.** If the user specifies `issues/`, or if an existing `issues/` directory is already used for the same purpose, adopt `issues/`. If an existing `doc/master/` directory exists, do not migrate it automatically; confirm which location to adopt.

```text
project/
├── AGENTS.md
├── tasks/                 # alternatively: issues/
│   ├── README.md
│   ├── backlog.md
│   ├── decisions.md
│   └── current.md
├── docs/
│   ├── spec/
│   └── design/
└── src/
```

- `README.md`: Storage location, management rules, task types, statuses, ID conventions, and key links.
- `backlog.md`: Source of truth for Epics/Tasks. A single file in the initial version.
- `decisions.md`: Index of project management decisions and pending decisions. Do not duplicate specification or design decision details here.
- `current.md`: Current focus, in-progress tasks, blockers, and handoff to the next session. Not the source of truth for status. Leave fine-grained update history to Git.

### 2.2 Initialization Rules
- On first run, check existing management files and the Git working tree.
- Do not overwrite existing files; ask the user if the target location is unclear.
- External task trackers such as GitHub Issues are not the source of truth in the initial version. Do not perform automatic synchronization.
- If both `tasks/` and `issues/` exist at the root, do not merge them automatically; confirm which is the source of truth.

## 3. Data Model
### 3.1 Hierarchy
The standard hierarchy is two levels: **Epic → Task**. Do not create a third level called Subtask. Granular work can be represented as a checklist inside a Task.

### 3.2 IDs
- Epic: `EPIC-0001`
- Task: `TASK-0001`
- Decision: `DEC-0001`
- Once issued, an ID is retained even after renaming, moving, or canceling, and is never reused.
- Sequential numbers must be greater than the maximum used number in existing files. Maintain records traceable in Git to prevent reuse of deleted IDs.

### 3.3 Epic Fields
Required: ID, Title, Status (validated). Standard: Goal. Optional: Priority.

### 3.4 Task Fields
Required: ID, Title, Type, Status, Priority, Description.
Optional: Epic, Depends on, Blocked by, Blocked reason, Acceptance Criteria, Specification, Design, Change, Evidence, Notes, Effort, Due.
Even if information is incomplete, a task can be registered as `inbox`. AI must not finalize acceptance criteria or estimates without authorization. Indicate undetermined values with `TBD` or omit them.

### 3.5 Type
`feature`, `change`, `bug`, `investigation`, `design`, `verification`, `improvement`, `maintenance`.

### 3.6 Status
`inbox`, `ready`, `in_progress`, `blocked`, `done`, `canceled`.
- `inbox`: Unorganized, `ready`: Prerequisites met, `in_progress`: Currently being worked on, `blocked`: Impediment exists, `done`: Acceptance criteria verified, `canceled`: Canceled.
- Handle status transitions flexibly; reopening from `done` is also permitted.
- When `blocked`, record the reason whenever possible. Do not automatically unblock solely because a dependency task is completed.

### 3.7 Priority
`critical`, `high`, `medium`, `low`. Unorganized tasks may default to `medium`, but indicate that it is provisional. Distinguish between AI recommendations and officially set values.

## 4. Markdown Format
### 4.1 backlog.md
```markdown
# Backlog

## EPIC-0001 Layer improvements
- Status: in_progress
- Priority: high
- Goal: Improve layer editing.

## TASK-0001 Layer opacity
- Epic: EPIC-0001
- Type: feature
- Status: inbox
- Priority: medium
- Depends on: []
- Specification: TBD
- Design: TBD
- Change: TBD

### Description
Allow users to adjust layer opacity.

### Acceptance Criteria
- TBD

### Notes
- Details to be clarified before implementation.
```

Each Task begins with `## TASK-NNNN`, and fields with the same name must not be duplicated. Optional descriptions and checklists can be placed under Task headings. Maintain a stable Markdown structure that is machine-validatable.

### 4.2 decisions.md
```markdown
# Project decisions

## DEC-0001 Storage compatibility
- Status: open
- Related Tasks: TASK-0001
- Source: docs/design/data/storage.md

### Question
Should old files remain readable?

### Options
- A: Preserve compatibility
- B: Provide migration

### Recommendation
B (proposal, not yet approved)
```

`Status` values are `open`, `decided`, `deferred`, `canceled`. Refer to the source of truth for detailed specification and design decisions; manage pending decisions and references here.

## 5. Task Operations
### 5.1 Registration
1. Check for duplicates or similarities with existing tasks.
2. Choose an appropriate unit (Epic or Task).
3. For an explicit registration request, register with minimal information. Leave critical unknowns in `inbox`.
4. For AI-inferred derived tasks, present the classification and rationale, and register only those approved.
5. Report the ID and summary after registration.

### 5.2 Update and Cancellation
- Title, description, status, priority, dependencies, and related specifications/designs can be updated.
- Officially update priority only when instructed by the user.
- Handle deletion requests as `canceled` in principle. Explicitly confirm if physical deletion is required.
- Check that changes do not break dependencies or Epics.

### 5.3 Completion
1. Verify acceptance criteria.
2. Check evidence of related design, implementation, and verification to the extent possible.
3. If evidence is insufficient, explicitly state the missing items and confirm with the user if necessary.
4. If completable, update status to `done`.
5. Re-evaluate related tasks and blockers, and **propose** new derived tasks. Do not register unapproved derived tasks without permission.

## 6. Derived Task and Change Impact Analysis
Inputs include new requests, specification changes, design changes (CHG-ID), implementation results, audit findings, etc.

1. Check the target Task/Epic and referenced specifications, designs, and code.
2. Investigate related areas as needed, such as API, DB, UI, storage format, compatibility, tests, and documentation.
3. Classify candidates into `Required` / `Conditional` / `Recommended` / `Optional`.
4. Present rationale, impact, overlap with existing tasks, and dependencies.
5. Register as Tasks after user approval. Propose splitting tasks that are too large, and turn tasks that are too small into checklists.
6. Do not recreate design change histories already managed by `mk-design`.

## 7. Dependencies and Blockers
- List only existing Task IDs in `Depends on`.
- Prohibit self-dependencies and circular dependencies. If a cycle is detected, do not finalize the change and present a remediation proposal.
- Warn on `canceled` or `blocked` dependencies and confirm unblocking conditions.
- When a dependency completes, re-evaluate whether related Tasks can be started. Keep `blocked` if other impediments remain.
- Present dependency graphs only when needed; do not perform complex scheduling at all times.

## 8. Recommending Next Work
### 8.1 Evaluation Criteria
Consider value, urgency, dependency-unblocking effect, neglect risk, effort, readiness to start, current focus, and available time. Mechanical summation of numeric scores is not required.

### 8.2 Recommendation Procedure
1. Extract `ready` or actionable `inbox` candidates from `backlog.md`.
2. Check unresolved blockers, critical pending decisions, and prerequisites.
3. Consider the user's available time or priority goals if provided.
4. Present up to around 3 items with reasons, prerequisites, and risks.
5. Make official priority changes only after user approval.

## 9. Status Inquiry and Reporting
For "What is the current status?", always re-read the current `backlog.md` and aggregate from it. Treat `current.md` as supplementary material.

- Total Task count and counts by status (only when needed)
- Current focus Epic and in-progress Tasks
- Blockers, pending decisions, and deadline/dependency risks
- Candidates ready to start next and recommendation reasons
- Refer to Git and related materials if recent changes are needed

Do not guess unmeasurable counts or progress percentages. Do not confuse status with implementation completion.

## 10. Pending Decisions
- `decisions.md` is a reference index for project management decisions and pending decisions in other documents.
- Reflect specification decisions in `mk-spec`'s source of truth and design decisions in `mk-design`'s source of truth.
- Record decision options, recommendation, rationale, impact, and related Tasks.
- When a decision is finalized, propose updating the source of truth via the corresponding Skill if needed. Do not consider it complete until reflection in the source of truth is confirmed.

## 11. Session End and Resumption
### End Triggers
Statements with clear intent to end or hand off, such as "That's all for today", "End work", or "Hand off to the next session".

### End Processing
1. Organize in-progress Tasks, verified completions, and unresolved issues.
2. Present new derived Tasks as candidates and add them to the backlog after approval.
3. Save the current focus, in-progress Task IDs, blockers/open questions, next recommended actions, and last verified timestamp in `current.md`.
4. Do not duplicate Git history, specifications, or design contents. Re-check the backlog and Git in the next session.

## 12. Integration with Other Skills
- `mk-idea`: Intake ideas as Epic/Task candidates.
- `mk-spec`: Reference requirements and pending decisions.
- `mk-design`: Reference DES-IDs, CHG-IDs, and design change history (`docs/design/history/`).
- `mk-implement`: Reference implementation results, changed files, test results, and Git evidence to re-evaluate Tasks.
- `mk-qa`: Turn uncovered requirements, open questions, and regression test design follow-ups in `docs/qa/test-plan.md` into Task candidates (do not directly edit QA artifacts).
- `mk-tester`: Register follow-up Tasks after approval from `FAIL` / `BLOCKED` etc. in `docs/qa/executions/<run-id>/report.md` (do not directly edit execution records).
- `mk-fix`: Turn investigation/fix follow-ups referencing `docs/issues/<issue-id>/` into Task candidates (do not duplicate technical investigation records; register AI-originated tasks only after approval).
- `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`: Create fix candidates from findings.

Automatic execution of other Skills is not a required feature in the initial version. Do not let other skills directly edit `tasks/`; instead, during status reporting and change impact analysis, `mk-master` performs a pull-based cross-scan of each skill's latest artifacts and read-only Git state according to `references/artifact-dictionary.md`, presenting unreflected progress or findings as approval-gated update proposals. If a Skill is unavailable, do not fabricate nonexistent results.

## 13. Git Operations and Conflicts
- Manage task management Markdown history with Git. Do not record fine-grained duplicate update logs separately.
- Git is the source of truth for code implementation history. `backlog.md` is the source of truth for task status.
- Do not discard uncommitted changes without permission. If multiple agents modify the same file, inspect the diff and report the conflict.
- Do not perform commits, pushes, or destructive Git operations without explicit user instruction.
- Full conflict resolution for concurrent edits and two-way synchronization with GitHub Issues are out of scope for the initial version.

## 14. Validation Scripts
Include the following in the Skill as needed:
- `scripts/backlog_lib.py`: Read-only parser for `backlog.md` (shared library).
- `scripts/validate_backlog.py`: Detects duplicate Task/Epic IDs, missing required fields (Status, and Type/Priority/`### Description` for Tasks), missing references, and format errors.
- `scripts/analyze_dependencies.py`: Detects self-dependencies, nonexistent dependencies, and circular dependencies, and reports blocker candidates.

Scripts are primarily for reading and validation; they must not automatically modify data without explicit instruction. Supplement semantic correctness with AI review.

## 15. Skill Package Structure
```text
mk-master/
├── SKILL.md
├── agents/ui_metadata.yaml
├── references/
│   ├── task-management.md
│   ├── priority-evaluation.md
│   ├── dependency-management.md
│   ├── change-impact.md
│   ├── project-status.md
│   ├── decision-management.md
│   ├── session-handoff.md
│   └── skill-integration.md
├── assets/templates/
│   ├── README.md
│   ├── backlog.md
│   ├── task.md
│   ├── current.md
│   └── decisions.md
└── scripts/
    ├── backlog_lib.py
    ├── validate_backlog.py
    └── analyze_dependencies.py
```

## 16. Acceptance Criteria
- [ ] Uses `tasks/` as standard, and also supports root `issues/` when specified.
- [ ] Does not overwrite or migrate existing management files without permission.
- [ ] Can add, update, and cancel Epics + Tasks in Markdown.
- [ ] Can register into `inbox` with minimal information and supplement details later.
- [ ] Registers derived tasks only after presenting candidates and receiving approval.
- [ ] Verifies acceptance criteria and evidence upon task completion, and re-evaluates related tasks.
- [ ] Can detect circular dependencies and broken references.
- [ ] Recommends priorities with rationale and respects user decisions.
- [ ] Aggregates status from the latest backlog and does not produce unsubstantiated numbers.
- [ ] Can manage pending decisions along with their reference sources.
- [ ] Can update `current.md` upon explicit session end.
- [ ] Does not duplicate sources of truth for Git, specifications, designs, or implementation.
- [ ] Can handle the same Markdown data across GitHub Copilot / Antigravity.

## 17. Confirmed Decisions
| Question | Decision |
|---|---|
| Q1 | Use Markdown as the source of truth |
| Q2 | Two-level hierarchy of Epic + Task |
| Q3 | Register derived tasks after approval |
| Q4 | AI recommends, user makes official decisions |
| Q5 | Verify acceptance criteria and evidence such as Git |
| Q6 | Organize handoff upon explicit end-of-work statement |
| Q7 | Reference artifacts from other Skills and reflect into tasks |
| Q8 | Lightweight Scrum + Kanban |
| Q9 | Consolidate Tasks into a single `backlog.md` |
| Q10 | Register with minimal information and elaborate when needed |
| Q11 | On completion, re-evaluate related Tasks and blockers, and propose derived candidates |
| Q12 | Manage independently per project. Storage defaults to root `tasks/`, with `issues/` also permitted |

## 18. Initial Version Exclusions and Future Extensions
- Two-way synchronization with GitHub Issues/Planner, cross-repository management, strict sprint operations, automatic effort actuals collection, and automatic task assignee allocation are not covered in the initial version.
- If tasks grow and a single `backlog.md` becomes unwieldy, a splitting approach that preserves IDs and links will be considered separately.
- Fully automatic determination of task completion is not performed.
