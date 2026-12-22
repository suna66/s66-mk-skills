# mk-design Official Specification

- Version: 1.0.0
- Status: Agreed Specification (Skill implementation is separate)
- Output Format: Markdown by default; Mermaid preferred for diagrams, SVG only when necessary

## 1. Purpose
Generate and update implementable design documents from specifications created by `mk-spec`. Analyze design impacts of specification changes, and leave design change history and reference guidance for implementation skills. Implementation code change history uses Git as the source of truth and is not duplicated here.

## 2. Inputs & Outputs
### Inputs
- Specifications in `docs/spec/**/*.md` and related materials
- Existing `docs/design/` and, if present, source code, configs, and tests
- User design instructions, design scope, and approval results
- When specification IDs are absent, identify items by requirement name or unique heading label

### Outputs
- Latest design documents in `docs/design/**/*.md`
- Necessary Mermaid diagrams and `docs/design/diagrams/*.svg`
- Per-design-change `docs/design/history/*.md` (also serving as handoff context for implementation skills)
- ADRs for major decisions (when needed)
- Standalone technical research reports `docs/design/research/RES-NNNN.md` (in `research` mode; non-canonical. Isolated PoC in `research/RES-NNNN/poc/` only when approved)
- Undecided items and verification results

## 3. Scope & Responsibilities
- Standard: Maintain `docs/design/` as the **single authoritative project SSOT**, covering L1 architecture diagrams and L2 modular current-state behavior, business rules, contracts, preserved `FR-*`/`AC-*`, component responsibilities, data models, auth/error boundaries, and ADRs.
- CI/CD, operational monitoring, deployment, and standalone security design are added only when explicitly instructed. However, authentication/authorization, data protection, and failure/exception handling essential to normal design are not omitted.
- L3 (complex algorithms, low-level class/function internals) is added when complexity warrants it or explicitly requested. Emit one `CHG-NNNN` (`history/*.md`) per approved update as the focused diff handoff for `mk-implement` and `mk-qa`; unspecified past `history/*.md` and `Superseded` ADRs are excluded from default AI reads.
- Do not arbitrarily alter the meaning of upstream requirements. Do not modify implementation code or make Git commits.

## 4. Recommended Directory Structure
```text
docs/design/
  README.md
  architecture.md
  components/
  interfaces/
  data/
  diagrams/
  decisions/
  history/
  research/       # research mode only (RES-NNNN.md; RES-NNNN/poc/ only when approved)
```
In small projects, avoid creating unnecessary directories and consolidate files. Record the overall table of contents, target scope, and design ID references in `README.md`.

## 5. Design Identifiers & Traceability
- Assign stable `DES-<領域>-<連番>` (`DES-<domain>-<seq>`) IDs to design headings (e.g., `DES-AUTH-001`). Preserve IDs across renames or moves, and never reuse deleted IDs.
- Map to specification IDs if present; otherwise record human-identifiable requirement names or heading labels (including parent headings if needed). Do not include paths, links, or URLs to specification files inside the generated design documents.
- Allow 1-to-many and many-to-1 mappings between specifications and designs.
- Place the traceability matrix in `README.md` or `traceability.md` depending on scale, and update it when specifications change.
- Report unmapped specifications, orphaned designs, and broken references during review. Escalate specification changes back to `mk-spec`.

## 6. New Design Workflow
1. Read specifications and existing assets, and extract scope, constraints, and undecided items.
2. Propose a file structure and design detail level suited to the system scale.
3. Design architecture, responsibilities, dependencies, interfaces, data models, key processes, and exception/boundary conditions.
4. Record options, rationale, and impact of major technical choices in ADRs.
5. Review alignment with specifications, contradictions, and implementability.
6. Ask the user about critical undecided items and save the approved design.
7. Create 1 initial design history entry as `CHG-0001`.

## 7. Specification Change & Design Update Workflow
1. Obtain the diff between the old and new specifications. If the old version is unknown, check Git history or similar; do not guess unconfirmed diffs and state them explicitly.
2. Classify changes into additions, modifications, and deletions, and trace affected design IDs from specification IDs or headings.
3. Analyze direct and indirect impacts (APIs, DB, state, UI, compatibility, tests, migration).
4. Separate mandatory changes, derived changes necessary for design, and optional improvement proposals.
5. **Present the proposed changes and impact scope and obtain approval before** updating the design documents. Do not mix unapproved proposals into the official design.
6. After approval, align the latest design documents, traceability matrix, and change history.
7. Verify and report remaining issues and undecided items.

## 8. Change History
- One history file per cohesive specification change. Consolidate into 1 entry even if multiple design documents are modified.
- Naming: Sequential number and short alphanumeric slug, such as `history/0002-add-authentication.md`.
- Required Fields: Change ID (e.g., `CHG-0002`), summary, reason for change, specification references, target design IDs and paths, before/after key points, impact scope, approval status, undecided items, and implementation notes.
- Existing history is immutable in principle. If a correction is needed, add a correction history entry and reference the original history.
- Always keep the design documents themselves up to date; do not settle for updating only the history.

## 9. Handoff to Implementation Skills
- Do not create or maintain a separate `implementation/pending.md`. Use design change history (`history/*.md`) as the handoff context for implementation skills.
- Each change history entry includes change ID, summary, target design IDs and file paths, specification references (ID/label), impact analysis, and implementation notes.
- Implementation skills reference the relevant design and change history, and manage implementation changes, completion, and verification evidence via Git commits, PRs, and test results. Task status is managed in an external ledger such as `mk-master`.
- Including `CHG-0002` in commit messages or PR descriptions is recommended, though `mk-design` does not write to Git.
- If a legacy `pending.md` remains, do not update or delete it automatically; report it as a candidate for migration/removal.

## 10. Discrepancies with Existing Code
- Reference existing code to the extent necessary for design when available.
- List discrepancies among specifications, design, and code, showing supporting evidence and impact.
- Do not automatically decide whether design or code is the source of truth. Ask the user to decide.
- If changing the design to match existing code would violate the specification, prioritize confirming the specification side.

## 11. Diagram Policy
- Prefer Mermaid for flows, sequences, states, classes, ER diagrams, and dependencies.
- Create SVGs only when Mermaid cannot accurately express the meaning.
- SVGs must be diffable text formats; scripts, event handlers, external resources, and embedded executable code are prohibited.
- Also document the meaning, constraints, and legend of diagrams in the Markdown body. Do not rely on diagrams as the sole source of truth.
- Verify Mermaid/SVG syntax and rendering with available validation tools, and report if unverified.

## 12. ADRs & Technical Research (`research` mode)
- Record only major technical choices or changes in `decisions/ADR-0001-*.md`.
- Fields: Context, Decision, Alternatives, Rationale, Trade-offs, Impact, Related Design IDs.
- For standalone technical research, library comparisons, or feasibility studies prior to design finalization, use `research` mode and output an evidence-backed research report to `docs/design/research/RES-NNNN.md` (non-canonical). Do not automatically update official designs, ADRs, or `CHG-*` from research alone. Creating/running a PoC requires explicit approval and must be isolated in `docs/design/research/RES-NNNN/poc/`.
- Record rationale for routine minor decisions in the body of the design document.

## 13. Review & Acceptance Criteria
- Major specification requirements have corresponding design elements.
- No duplicate or reused design IDs, and all links are valid.
- No major contradictions in APIs, data types, exceptions, boundary conditions, or dependencies.
- Impact scope is presented on changes, and the official design is updated only after approval.
- Design sections are traceable from change history.
- Implementation Git history is not duplicated on the design side.
- Out-of-scope CI/CD, monitoring, deployment, or standalone security designs are not added without instruction.
- Unknowns are not finalized by guessing; they are left as questions or undecided items.

## 14. Skill Package Structure (Upon Implementation)
```text
mk-design/
  SKILL.md
  agents/ui_metadata.yaml
  references/
    design-principles.md
    document-structure.md
    detailed-design.md
    diagram-guidelines.md
    change-management.md
    traceability.md
    review-checklist.md
  assets/templates/
    architecture.md
    component.md
    api.md
    data-model.md
    change-history.md
    adr.md
  scripts/
    validate_design.py
    check_traceability.py
```
Re-evaluate the necessity of scripts at implementation time, and test any adopted scripts. Keep the execution flow concise in `SKILL.md` and separate details into `references/`.

## 15. Agreed Options
- Q1 B: L2-centered, L3 when needed
- Q2 B: Use specification IDs if present, otherwise headings
- Q3 B: One history file per change
- Q4 B: Reference context for implementation via change history (`history/*.md`) (do not create a separate `pending.md`)
- Q5 B: Reference existing code if available
- Q6 B: Present proposed changes and impact, then update after confirmation
- Q7 B: ADRs only for major decisions
- Q8 B: Application, DB, API, and infrastructure as baseline; add CI/CD, operational monitoring, deployment, and standalone security design when instructed
- Q9 B: Per cohesive unit of specification change
- Q10 C: Manage implementation change history in Git
- Q11 C: Report and confirm discrepancies between code and design

## 16. Example Invocations
- `"Create a new design with mk-design based on docs/spec"` (`「docs/specを元にmk-designで新規設計して」`)
- `"Analyze the impact of the specification change and propose design updates"` (`「仕様変更の影響を分析して、設計更新案を出して」`)
- `"Reflect the approved change proposal into the design docs, and update the history and implementation reference info"` (`「承認した変更案を設計書へ反映し、履歴と実装向け参照情報を更新して」`)
- `"Include CI/CD and monitoring design for this project"` (`「このプロジェクトではCI/CDと監視設計も含めて」`)
