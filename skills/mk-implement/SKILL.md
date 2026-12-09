---
name: mk-implement
description: implement software changes from markdown specifications and designs with github copilot or antigravity agents; use for design-driven coding, new features, bug fixes, chg-id implementation handoffs, tests, and verification while following agents.md and git safeguards.
---
# mk-implement

Implement software using the host coding agent's native editing, command, and test capabilities. Do not require a `/implement` command or a particular agent API. Preserve the responsibilities of `mk-spec`, `mk-design`, and `mk-agents`; do not build a separate implementation tracking system.

## Establish the task
1. Inspect the working tree (`git status` when available) before edits. Preserve all pre-existing user changes; never discard or overwrite them. Read applicable `AGENTS.md` instructions and project conventions.
2. Determine the mode: **new implementation**, **CHG-ID design change**, or **bug fix**. Consult `references/design-integration.md` for locating requirements, design, and change history.
3. Read relevant `doc/spec/`, `doc/design/`, existing code, tests, and configuration. For a CHG-ID, resolve `doc/design/implementation/pending.md`, `history/*.md`, affected DES-IDs and paths. If a reference is missing, inspect available sources and disclose the gap rather than inventing requirements.
4. Classify prospective changes as required, related, optional, or out-of-scope. Implement required and necessary related changes only. Follow `references/implementation-workflow.md` and `references/implementation-rules.md`.

## Approval gate
- For small, unambiguous changes, proceed directly.
- For large changes, present the proposed files, approach, compatibility impact, and risks; obtain user approval **before implementation**.
- Regardless of size, pause affected work for destructive changes, potential data loss, changes to public API contracts, authentication/authorization models, significant architecture decisions, or material spec/design conflicts. Explain alternatives and ask for a decision.
- If no design exists, allow small fixes. Recommend `mk-design` before substantial new functionality or structural changes.
- Make minor internal choices independently; do not silently amend specifications or authoritative design documents. See `references/error-handling.md`.

## Implement and verify
1. Use the coding agent's normal capabilities and existing project patterns. Minimize unrelated refactoring and dependency additions.
2. Add or update necessary tests with the existing test framework; cover relevant success, failure, boundary, state, and regression cases.
3. Run applicable build, typecheck, lint, unit, integration, and regression checks. Investigate failures to distinguish introduced regressions from unrelated pre-existing failures. Do not alter assertions merely to force success.
4. Check implementation against applicable specification and DES-IDs. Report partial implementations and unverifiable conditions accurately. See `references/verification.md`.
5. Recommend `mk-project-audit`, `mk-dependency-audit`, or `mk-security-review` when risks warrant them; do not automatically launch comprehensive audits.

## Git and reporting
- Use read-only Git commands as needed. **Do not commit unless explicitly requested by the user; do not push or perform destructive Git operations without explicit authorization.** Include `[CHG-0002]` in commit/PR descriptions when relevant. See `references/git-integration.md`.
- Do not create a separate implementation history, completion database, or progress Markdown. Treat Git as the implementation history; `pending.md` is a design handoff index, not a status ledger.
- Finish with a concise report of change/CHG-ID, files edited, related design IDs, verification outcomes (passed/failed/not run), outstanding issues, and Git actions. Use `assets/templates/implementation-result.md` as an optional response format, not a required output file.
