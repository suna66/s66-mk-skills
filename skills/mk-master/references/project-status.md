# Project status
Read the current authoritative backlog for every status query. Count actual TASK headings and statuses, not Epic headings or summary text. Report focus, in-progress work, blockers, open decisions, and up to three next-action suggestions. Use current.md for session context only and verify stale claims. Do not infer completion from commits or fabricate counts, deadlines, or percentages. If data is missing, say which data is unavailable.

## Pull-based artifact scan
To stay current without requiring other skills to edit `tasks/` or `issues/`, inspect available latest outputs per `references/artifact-dictionary.md` (only directories that exist in the project):
- `docs/spec/` (upstream requirement inputs; readiness level / open high-priority questions / unintegrated items)
- `docs/design/` (single authoritative SSOT), latest active `CHG-*` in `docs/design/history/` (for unimplemented changes), and `docs/design/research/` (recent `RES-*`); skip older completed `history/` and `Superseded` ADRs unless explicitly requested or checking an active `CHG-*`
- `docs/qa/test-plan.md` and `docs/qa/executions/RUN-*/report.md` (open `QA-Q*`, recent `FAIL`/`BLOCKED`)
- `docs/verify/VER-*.md`, `docs/integration/findings.md` (unresolved `VER-F*`, `INT-F*`); inspect `docs/review/REV-*.md` only when explicitly requested or checking an active review item
- `docs/issues/*/fix-plan.md` & `verification.md` (only when explicitly requested or tracking an active `BUG-*`)
- `docs/audit/` & `docs/security/` (`PAUD-*`, `DAUD-*`, `SEC-*`) and `docs/reverse/handoff/mk-master.md`
- Read-only `git status` / recent `git log` (for `[CHG-*]` or implementation evidence)

Compare these observations against `backlog.md` and list any unreflected items as **proposed status updates or candidate tasks** for user approval; never silently mutate `backlog.md`.
