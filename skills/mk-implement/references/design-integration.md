# Design integration

## Locate authoritative inputs
1. Read user instructions and applicable `AGENTS.md` (including nested instructions when present).
2. Read relevant authoritative `docs/design/**/*.md` (consult `docs/design/README.md` for navigation; skip unspecified past `history/` and `Superseded` ADRs) and `docs/qa/**/*.md` when present for designed test scenarios/cases. Do not read `docs/spec/**/*.md` by default—fall back to it only when no design exists yet, when explicitly requested, or in legacy/migrating repos where `docs/design/` references `FR-*`/`AC-*` IDs without their behavior/AC body yet (suggest integrating them via `mk-design`).
3. For a change request such as `CHG-0002` (or `CHG-<PREFIX>0002` in `.developer` prefix mode), locate the matching `docs/design/history/NNNN-*.md` or `docs/design/history/<PREFIX>NNNN-*.md` record first and use its affected `DES-*`/paths list to scope which design files to read.
4. Resolve affected `DES-AREA-001` IDs (and preserved `FR-*`/`AC-*` IDs) to their actual design headings/files. Confirm referenced files and IDs exist. Consider dependent interfaces, data, tests, and migrations.
5. Inspect existing code, tests, and Git history for implementation context. Do not infer unfinished work solely from design history (or any legacy `pending.md`); use the working tree and Git evidence to assess existing changes.

## Missing or conflicting information
- Missing CHG-ID or broken links: search within the project for the literal ID; if still unresolved, report the gap and ask for a valid target rather than fabricating it.
- Conflicting spec, design, code, or user instruction: identify the exact discrepancy and impact. Do not assume the newest-looking document is authoritative.
- No design: allow a clearly bounded minor fix; recommend a design step for substantial work.
- Never modify specifications or authoritative design to make code appear compliant; return design questions to `mk-design`.
