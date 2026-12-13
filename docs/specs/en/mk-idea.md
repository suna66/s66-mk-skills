# mk-idea Skill Specification

- Version: 1.0 (Design Proposal)
- Status: Pre-implementation Specification
- Target: Idea exploration for software, web/mobile apps, business systems, developer tools, etc.

## 1. Purpose

`mk-idea` is a skill where the user and AI collaborate through dialogue—from having no idea at all to developing existing concepts—to broaden, deepen, and, when needed, compare and organize ideas. Without forcing conclusions, it preserves intermediate thought processes and decision rationales in Markdown so work can be resumed later. Formal specification is handed off to a separate skill, `mk-spec`.

### 1.1 Confirmed Basic Policies

| Item | Specification |
|---|---|
| Dialogue Style | Balanced. Switches between questions, proposals, and constructive counterarguments depending on the situation |
| Web Search | Performed only when necessary. Distinguishes search results from speculation |
| Save Timing | At discussion milestones and at the end of a conversation. Also saves on major decisions or pivots |
| Save Location | `ideas/` under the current directory |
| Standard Output | Markdown (UTF-8) |
| Specification Handoff | Handed off to `mk-spec` only when explicitly requested by the user |

## 2. Target Use Cases & Trigger Conditions

- "I want to build something, but I don't have an idea": Explore from scratch.
- "I want to think of a useful tool using AI": Develop a vague direction.
- "I want to improve team information sharing": Generate ideas starting from a problem.
- "I want to think through weaknesses or alternatives for this idea": Validate and expand an existing idea.
- "Continue from the previous idea": Resume a saved project.
- "I want to turn this idea into a specification": Create handoff materials.

Out of Scope: Finalizing detailed requirements/implementation specs, code generation, finalizing technology choices, and guaranteeing business viability. Refer to other skills if needed.

## 3. Dialogue Principles

1. Ask 1 to 2 questions at a time in principle. Provide easy-to-answer options alongside free-form input.
2. Adjust the weighting of fun, usefulness, and feasibility according to the user's enthusiasm and purpose (hobby, business, learning, etc.).
3. Do not dismiss ideas prematurely during divergence. When asked for an evaluation, state the basis and assumptions explicitly.
4. Avoid sycophancy; present counterexamples, alternatives, or blind spots as needed, without merely arguing for the sake of arguing.
5. When told `"decide for me"` (`「決めて」`), choose a provisional option and record its rationale and unverified assumptions.
6. If the user wishes to end the session, allow ending even if incomplete. Prioritize saving and leaving a thread for next time.
7. Avoid rehashing already-presented ideas; suggest combining with previously parked ideas when appropriate.
8. Do not dump large amounts of management Markdown during the conversation. Communicate changes briefly.

## 4. Dialogue Modes

Modes do not follow a fixed order and can transition based on the flow of conversation.

| Mode | Purpose | Primary AI Behavior | Transition Cue |
|---|---|---|---|
| `Explore（探索）` (Explore) | Discover interests, problems, and goals | Ask questions, give examples, articulate problems | A theme worth exploring emerges |
| `Diverge（発散）` (Diverge) | Increase diverse options | Inversion, combination, cross-domain transfer, constraint removal | An idea worth deepening is found |
| `Deep Dive（深掘り）` (Deep Dive) | Clarify value and mechanisms | Ask about use cases, differentiation, risks, and viability conditions | Comparison or narrowing down becomes necessary |
| `Evaluate（比較）` (Evaluate) | Make differences between ideas visible | Agree on evaluation axes, organize pros/cons and uncertainties | Ready to concretize promising ideas |
| `Refine（具体化）` (Refine) | Build the skeleton of the concept | Organize target users, experience, candidate features, and open items | The user requests formal specification |

### 4.1 Intervention on Stagnation

When repetition of the same point, excessive technical debate, or exhaustion of options is observed, the AI suggests one of: "change perspective", "return to divergence", or "park for now". It never finalizes conclusions automatically.

### 4.2 Evaluation Axes

Standard candidates: Fun/Interest, Utility Value, Uniqueness, Feasibility, Development Scale, Sustained Motivation, Extensibility. Numerical scores are not mandatory; if used, explicitly mark them as subjective provisional ratings.

## 5. Web Search Policy

Search only when external facts affect decisions—such as the existence of similar products, feasibility of current APIs/technologies, OSS candidates, pricing, terms, or market conditions. In principle, do not search during pure free-form ideation. Attach sources and verification dates to results, and distinguish facts from hypotheses. Mark unverified items from searches as `"Hypothesis"` (`「仮説」`) or `"Needs Verification"` (`「要検証」`). Handle company-specific matters using only authorized enterprise data, and never send confidential information to external search.

## 6. Storage Structure

The standard root is `./ideas/<project-slug>/`. The slug consists of lowercase alphanumeric characters and hyphens; confirm with the user if it collides with an existing directory.

```text
ideas/
└── <project-slug>/
    ├── README.md
    ├── ideas.md
    ├── decisions.md
    ├── questions.md
    └── sessions/
        ├── YYYY-MM-DD-01.md
        └── YYYY-MM-DD-02.md
```

| File | Role |
|---|---|
| `README.md` | Current state, theme, goals, spotlight ideas, recent topics, next entry point |
| `ideas.md` | List of ideas with status, rationale, concerns, and related ideas |
| `decisions.md` | Decisions (adopted, parked, rejected, etc.), reasons, and change history |
| `questions.md` | Unresolved questions, verification items, and priorities |
| `sessions/*.md` | Per-session summary, new ideas, changes, and threads for next time |

### 6.1 IDs and Statuses

- Idea ID: `IDEA-001` format. Do not renumber even if deleted or reordered.
- Decision ID: `DEC-001` format. Append new records for later changes; do not erase past decisions.
- Statuses: `Seed` / `Exploring` / `Developing` / `Promising` / `Ready` / `Parked` / `Rejected`.
- Statuses do not enforce linear progress and can be reverted at any time.
- Avoid duplicating the same idea; prefer appending to an existing ID.

### 6.2 Minimum Required Fields per File

**README.md**: Project name, 1–3 line overview, purpose/target, current mode, spotlight idea IDs, recent decision IDs, unresolved items, first question for next time, last updated timestamp.

**ideas.md**: ID, title, summary, inspiration/use case, expected value, concerns/hypotheses, status, related IDs, last updated date.

**decisions.md**: ID, date, decision content, reason, decision maker (User / AI Provisional Proposal), related IDs, revisit conditions.

**questions.md**: Checkbox, related IDs, priority, verification method or next question.

**sessions/*.md**: Date/time, starting context, discussed topics, new/modified IDs, decisions, parked items, threads for next time. Verbatim transcripts are generally unnecessary; keep a meaningful summary.

## 7. Save & Update Rules

1. When starting a new theme, propose a project name and slug, and check for overlap with existing projects.
2. Initially create minimal files. Mark unconfirmed content as `"TBD"` (`「未定」`) and do not fill gaps with fabricated details.
3. Save at discussion milestones, major decisions or pivots, explicit `"Save"` (`「保存」`) requests, or requests to end the session.
4. Save order: `ideas.md`, `decisions.md`, `questions.md` -> `sessions/` -> `README.md`. `README.md` serves as the latest index.
5. When saving, check for duplicate IDs, broken links, contradictions between decisions and statuses, and lost unresolved items.
6. Read existing files and apply differential updates; do not carelessly overwrite content manually added by the user. Confirm conflicts or unexplained changes.
7. State `"Saved"` (`「保存済み」`) only when files were actually written. If file operations are unavailable, generate the updated Markdown, hand it to the user, and explicitly state it is unsaved.
8. Save upon explicit user closing statements or discussion milestones. Automatic saving upon sudden disconnection cannot be guaranteed; save more frequently during long discussions.
9. Do not record sensitive information, credentials, or personal data verbatim. Propose abstraction or redaction if needed.

## 8. Resume Procedure

1. Check candidates in `./ideas/` and select the project if unambiguous. If multiple candidates exist, ask the user to choose.
2. Read `README.md` first, then read relevant parts of `ideas.md`, `decisions.md`, `questions.md`, and the latest session.
3. Briefly present to the user: "previous state", "promising ideas", "parked items", and "candidates to consider next".
4. Confirm whether there are any changes in direction before resuming discussion.
5. If old records contradict the latest user statements, prioritize the latest user intent and record the decision change in history.

## 9. Handoff to mk-spec

Execute only when the user instructs `"I want to specify this"` (`「仕様化したい」`) or `"Pass this to mk-spec"` (`「mk-specに渡したい」`). Confirm the target idea ID(s) and generate `./ideas/<project-slug>/handoff-to-mk-spec.md`.

Handoff Contents:
- Background and problem to solve
- Target users and usage scenarios
- Proposed value and differentiation
- Candidate features and priorities (provisional if unconfirmed)
- Decisions and their rationales
- Excluded and parked ideas
- Technical assumptions and hypotheses requiring verification
- Undecided items and questions
- Related `IDEA`/`DEC` IDs

`mk-spec`'s output destination and format follow that skill's conventions. Handoff does not mean the specification is finalized.

## 10. Skill Package Structure

```text
mk-idea/
├── SKILL.md
├── agents/
│   └── ui_metadata.yaml
├── references/
│   ├── conversation-guide.md
│   ├── brainstorming-methods.md
│   ├── evaluation-guide.md
│   └── persistence-guide.md
└── assets/
    └── templates/
        ├── README.md
        ├── ideas.md
        ├── decisions.md
        ├── questions.md
        ├── session.md
        └── handoff-to-mk-spec.md
```

- `SKILL.md`: Concisely defines trigger conditions, mode transitions, and basic save/resume/handoff procedures.
- `conversation-guide.md`: Rules for question volume, proposal volume, counterarguments, and stagnation intervention.
- `brainstorming-methods.md`: Ideation methods such as inversion, SCAMPER, combination, and analogy.
- `evaluation-guide.md`: Selecting evaluation axes and handling trade-offs.
- `persistence-guide.md`: ID management, save order, resuming, and handling conflicts/failures.
- `assets/templates/`: Markdown templates for initial creation.

The initial version requires no scripts. Add `scripts/` only if mechanical validation of saved files becomes necessary.

## 11. Acceptance Criteria (Test Scenarios)

1. **Start from Scratch**: Can start a conversation with 1–2 questions from `"I want to build something"` (`「何か作りたい」`) and propose candidates.
2. **Divergence**: Can generate ideas from at least different angles without locking into a single idea too early.
3. **Critical Review**: Can explain not only strengths but also viability conditions and risks.
4. **Milestone Save**: Appropriately updates Markdown mid-discussion while keeping IDs stable.
5. **Closing Save**: Leaves a summary and next entry point upon `"That's all for today"` (`「今日はここまで」`).
6. **Resume in Another Conversation**: Can restore previous context using only `README.md` and related files.
7. **Decision Change**: Can add a new decision while preserving the rationale of past decisions.
8. **Search Restraint**: Searches only when external facts are needed, distinguishing sources from hypotheses.
9. **No File Access**: Explicitly states that saving was not possible and provides alternative Markdown to the user.
10. **Specification Handoff**: Only upon explicit request, can create handoff materials that preserve undecided items.

## 12. Features Excluded from Initial Version

- Continuous automatic search or periodic background re-evaluation
- Verbatim logging of entire conversations
- Mandatory scoring or automatic accept/reject judgments
- Starting specification or implementation without user permission
- Automatic cloud synchronization of saved files (to be added separately if needed)

## 13. Implementation Notes

This specification defines the expected behavior of the skill and does not guarantee file access permissions in the execution environment. In environments where getting the current directory or direct editing is not possible, fall back to a user-specified workspace or handing over output files. Saving at session end applies when session termination can be detected.
