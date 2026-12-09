# Change management and approval gate
1. Identify the old-to-new specification diff; disclose uncertainty if the baseline is unavailable.
2. Classify additions, changes, and deletions. Trace specification references to design IDs and downstream API, DB, UI, tests, and migration effects.
3. Distinguish mandatory changes, necessary derived changes, and optional improvements.
4. Present proposed edits and impact analysis; await explicit user approval. Do not change authoritative design artifacts before approval.
5. After approval, update the current design, traceability, `history/NNNN-slug.md`, and `implementation/pending.md` together.
6. Assign one `CHG-NNNN` ID per coherent specification change. Record rationale, specification references, affected design IDs and paths, before/after summary, impacts, approval, open questions, and implementation notes.
7. Treat `pending.md` as an implementation handoff index, not a progress tracker. Git commits, PRs, and test results are the source of truth for implementation history and completion. Recommend including the CHG ID in commit/PR descriptions.
8. Preserve history records; issue a new linked correction record rather than rewriting old history.
