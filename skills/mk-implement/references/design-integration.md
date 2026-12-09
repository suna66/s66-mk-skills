# Design integration

## Locate authoritative inputs
1. Read user instructions and applicable `AGENTS.md` (including nested instructions when present).
2. Read relevant `doc/spec/**/*.md` and `doc/design/**/*.md`; consult `doc/design/README.md` for navigation.
3. For a change request such as `CHG-0002`, locate the entry in `doc/design/implementation/pending.md` and the referenced `doc/design/history/NNNN-*.md`.
4. Resolve affected `DES-AREA-001` IDs to their actual design headings/files and corresponding specification IDs or file+heading references. Confirm referenced files and IDs exist. Consider dependent interfaces, data, tests, and migrations.
5. Inspect existing code, tests, and Git history for implementation context. Do not assume `pending.md` indicates work is still unimplemented; use the working tree and Git evidence to assess existing changes.

## Missing or conflicting information
- Missing CHG-ID or broken links: search within the project for the literal ID; if still unresolved, report the gap and ask for a valid target rather than fabricating it.
- Conflicting spec, design, code, or user instruction: identify the exact discrepancy and impact. Do not assume the newest-looking document is authoritative.
- No design: allow a clearly bounded minor fix; recommend a design step for substantial work.
- Never modify specifications or authoritative design to make code appear compliant; return design questions to `mk-design`.
