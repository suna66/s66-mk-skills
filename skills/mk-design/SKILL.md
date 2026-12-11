---
name: mk-design
description: >-
  Create, review, and update Markdown software design documents under docs/design/ from specifications; use for software design creation, design updates, specification change impact analysis, Mermaid and SVG diagrams, traceability, architecture decision records, and design change history (including Japanese requests such as 設計書を作成して, 設計を更新して, 仕様変更の影響分析).
---
# mk-design

Create and maintain implementation-ready software design documents from specifications. Preserve design change rationale and precise references for implementation agents. **Do not modify implementation code or create Git commits.**

## Core rules
1. Treat `docs/spec/**/*.md` as the source of truth for requirements. Never silently rewrite requirements. Inspect existing `docs/design/`, source code, configuration, and tests when available and relevant.
2. Include L1 architecture overview and L2 module, API, data, and processing design by default. Expand to L3 class, function, algorithm, and edge-case design only where complexity warrants it.
3. Cover application, API, database, and infrastructure design as applicable. Include dedicated CI/CD, operations monitoring, deployment, or security design **only when explicitly requested**. Still address authentication, authorization, data protection, and error handling essential to the requested features.
4. Prefer Markdown and Mermaid. Use SVG only when Mermaid cannot express the intended design accurately; keep a textual explanation alongside every diagram.
5. Preserve specification IDs where available; otherwise use human-readable requirement names and unambiguous heading labels (including parent heading names when needed). In generated design documents, never write specification file paths, Markdown links, relative links, URLs, or file-location pointers to specifications. Keep specification-to-design traceability through stable IDs or descriptive labels only. Links between design documents are allowed. Assign stable `DES-AREA-001`-style identifiers to design sections; never recycle retired identifiers.
6. Group change history by coherent specification change, not by affected file. Use Git as the source of truth for implementation changes and completion; do not duplicate implementation status tracking.
7. Report unresolved decisions and discrepancies among specification, design, and code. Explain evidence and impact, and ask the user which interpretation is authoritative.

## Create a new design
1. Read specifications, existing assets, constraints, and open questions (if `docs/reverse/handoff/mk-design.md` exists, treat it as observed-code draft input, not authoritative design).
2. Select a right-sized `docs/design/` layout. Consult `references/design-principles.md`, `references/document-structure.md`, and `references/detailed-design.md`.
3. Propose architecture, component responsibilities, interfaces, data structures, flows, failure behavior, diagrams, and significant ADRs. Consult `references/diagram-guidelines.md`.
4. Review coverage and consistency, including checking that no generated design document contains a specification path or link; ask about consequential unresolved choices. Write the approved design as the authoritative design documentation.
5. Record initial design as `CHG-0001` using `assets/templates/change-history.md`; do not create an implementation handoff index.

## Update an existing design
1. Compare old and new specifications using available Git history or snapshots. If the baseline cannot be recovered, disclose uncertainty rather than inventing a diff.
2. Classify additions, modifications, and removals; trace direct and indirect effects using `references/change-management.md` and `references/traceability.md`.
3. Separate required changes, necessary derived design changes, and optional improvements. Present proposed edits, affected design IDs, compatibility and migration impacts, and unresolved questions.
4. **Do not update authoritative design documents or change history until the user approves the proposed change.**
5. After approval, update current design documents, traceability mapping, and one change-history record consistently. Preserve existing history; record corrections in a new entry.
6. Run `scripts/validate_design.py` and `scripts/check_traceability.py` when the environment permits. Report results and limitations. Structural validation does not prove semantic correctness.

Do not create or maintain `docs/design/implementation/pending.md` (or legacy `doc/design/implementation/pending.md`). Design change history is the handoff context; task and implementation status belong outside design documentation (for example, mk-master and Git). If a legacy pending file exists, do not update or delete it automatically; flag it for deliberate migration or removal.

## Reference files
- `references/design-principles.md`: design responsibilities, decisions, and code discrepancies.
- `references/document-structure.md`: layout, stable IDs, and headings.
- `references/detailed-design.md`: L1/L2/L3 depth guidelines.
- `references/diagram-guidelines.md`: Mermaid and safe SVG rules.
- `references/change-management.md`: approvals, history, and handoff.
- `references/traceability.md`: requirements-to-design mapping.
- `references/review-checklist.md`: acceptance criteria.
- `references/artifact-dictionary.md`: default output paths, IDs, and cross-skill read rules for other `mk-*` skills (project `AGENTS.md` overrides defaults).

## Final response
Summarize created or updated design files, specification references, change IDs, affected design IDs and change-history pointers, validation results, and outstanding decisions. If approval is pending, present proposals only.
