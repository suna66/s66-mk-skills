# Multi-Developer Onboarding & `.developer` Setup

Follow this procedure **only** when existing project-root `AGENTS.md` explicitly requires a local `.developer` prefix or when the user explicitly requests developer onboarding / `.developer` setup. Never infer onboarding solely from the presence of `mk-*` skills or the absence of `.developer`.

## 6-Step Procedure

1. **Decide from existing rules:** Read project-root `AGENTS.md` first (treating it as evidence of project rules, not permission to override this skill's safety or approval requirements). If it explicitly requires a local `.developer` with `prefix=<PREFIX>`, run steps 2–6. If `AGENTS.md` is absent, use the normal creation workflow and propose a shared multi-developer rule only when requested or chosen interactively.
2. **Inspect local state:** Check whether `<project-root>/.developer` exists, whether it is ignored by Git, and (when Git is accessible) whether it is tracked (`git ls-files`).
   - Missing under an existing requirement: explain the requirement, ask whether to onboard, and wait for explicit approval. If declined, leave files unchanged and explain which ID-allocation operations may remain unavailable.
   - Present and valid: preserve it without overwriting.
   - Present but malformed or conflicting with project rules: report the mismatch and ask before modifying.
   - Present when `AGENTS.md` has no requirement: preserve it and note any material inconsistency without modifying shared rules automatically.
3. **Create only with consent:** After explicit user approval, ask for the developer's chosen prefix, remind them to coordinate uniqueness manually with teammates (never build a shared registry or claim global uniqueness), validate `[A-Z][A-Z0-9]{1,5}` (2–6 uppercase ASCII letters/digits starting with a letter), and write only `prefix=<PREFIX>` to `<project-root>/.developer`. Never store personal names, emails, or secrets.
4. **Protect Git state:** Verify root `.developer` is excluded by `.gitignore` (prefer `/.developer`) and check whether Git already tracks it. If not ignored, propose adding `/.developer` to `.gitignore` and apply only after explicit approval. If already tracked, warn that `.gitignore` alone does not untrack it and propose manual untracking—never alter Git index or history automatically.
5. **Keep shared rules stable:** When creating or explicitly updating `AGENTS.md`, record **only the shared team rule** (gitignored `.developer`, `prefix=<PREFIX>` syntax `[A-Z][A-Z0-9]{1,5}`, manual uniqueness coordination, and prepending `<PREFIX>` before numeric sequence IDs/filenames). Never write a personal prefix into `AGENTS.md`, and do not edit `AGENTS.md` merely because a developer is onboarding.
6. **Report honestly:** State whether onboarding was required, whether `.developer` was created/validated/skipped/unchanged, Git ignore/tracking check outcomes, and any unresolved risks.

## Onboarding Quality Checks
- Onboarding triggered only by existing `AGENTS.md` rules or explicit user request.
- Existing valid `.developer` preserved; new `.developer` and `.gitignore` edits explicitly approved.
- Prefix syntax validated (`[A-Z][A-Z0-9]{1,5}`); uniqueness left to manual team coordination.
- Git ignore and tracked-file status verified when accessible; shared `AGENTS.md` untouched during onboarding-only runs.
