# Integration with mk-series
- mk-idea: turn promising ideas into Epic/Task candidates.
- mk-spec: link requirements and unresolved questions; do not rewrite specifications.
- mk-design: link DES IDs, CHG IDs, and design change history (`docs/design/history/`); do not duplicate design decisions.
- mk-implement: use implementation reports, tests, and Git evidence to reassess tasks; do not treat an implementation report alone as automatic task completion.
- mk-qa: turn uncovered requirements, open QA questions, or regression test design follow-ups from `docs/qa/test-plan.md` into Task candidates; do not edit QA artifacts directly.
- mk-fix: register investigation/fix follow-up Task candidates referencing `docs/issues/<issue-id>/` without duplicating technical root-cause logs; wait for user approval before adding AI-derived tasks.
- mk-project-audit, mk-dependency-audit, mk-security-review: propose follow-up tasks from findings.
Read existing outputs and suggest the relevant skill; do not require or pretend automatic cross-skill invocation. The backlog owns task status, spec owns requirements, design owns architecture, and Git owns implementation history.
