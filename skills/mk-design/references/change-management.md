# Change management and approval gate
1. Compare the incoming requirement/change request (`docs/spec/` or clear direct user change request) against the current authoritative `docs/design/` (and Git history when comparing old vs new specs); disclose uncertainty if the baseline is unavailable.
2. Classify additions, changes, and deletions. Trace integrated requirement/AC IDs or human-readable requirement labels (not specification paths or links) to design IDs and downstream API, DB, UI, tests, and migration effects.
3. Distinguish mandatory changes, necessary derived changes, and optional improvements.
4. Present proposed edits and impact analysis; await explicit user approval. Do not change authoritative design artifacts before approval.
5. After approval, update the authoritative design (preserving integrated `FR-*`/`AC-*` alongside `DES-*`), traceability, and `history/NNNN-slug.md` (or `history/<PREFIX>NNNN-slug.md` when `.developer` is active) together.
6. Assign one `CHG-NNNN` (or `CHG-<PREFIX>NNNN` when `.developer` is active) ID per coherent change. Record rationale, requirement/AC references, exact affected design IDs and file paths, before/after summary, impacts, approval, open questions, and implementation/QA notes—so `mk-implement` and `mk-qa` can read only the affected design files.
7. Do not create or update an implementation handoff index. Keep affected design IDs, paths, and implementation/QA considerations in the change-history record. Task status belongs to mk-master; Git commits, PRs, and tests document implementation completion. Recommend including the CHG ID in commit/PR descriptions.
8. Preserve history records; issue a new linked correction record rather than rewriting old history.
