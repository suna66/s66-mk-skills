# Evidence and execution report contract

## Run ID and destinations

- Use `RUN-<PREFIX>-<YYYYMMDDhhmmss>` with a 14-digit UTC allocation timestamp (24-hour clock), e.g. `RUN-KOU-20261213054205`. Use a valid `.developer` prefix when available; ask for a valid prefix if missing or invalid in multi-developer mode. Otherwise default to `LOCAL` if no valid prefix is configured.
- Check both destination roots for the ID. Reserve the report directory with non-overwriting creation; if the ID already exists in either root, allocate a new timestamp at the next unused actual second. Do not overwrite, rename, or remove old runs, including legacy sequential RUNs.
- Under `docs/qa/executions/<run-id>/`, write only `report.md`. Do not put raw logs, per-case files, screenshots, or scripts here.
- After confirming Git exclusion, create project-root `.runner/` if needed and a new `.runner/<run-id>/` directory. Set browser/client output paths there before execution. Keep detailed attempts, redacted screenshots/traces and logs, and any generated one-run scripts there. Do not add permanent automation or copy the input recordings wholesale.
- Before saving local artifacts, ensure the target project's root `.gitignore` excludes `/.runner/`; append the entry if needed without replacing existing rules. In a Git worktree, check that the path is ignored (e.g. `git check-ignore` on the intended artifact paths) and that `.runner/` has no tracked files (e.g. `git ls-files -- .runner/`). Do not write local artifacts if ignore protection cannot be confirmed, `.runner/` is tracked, or the destination redirects outside the project. Do not untrack files. Report the limitation in the summary; continue only if the run can proceed safely without local artifacts.

## Shared summary

- Record run ID, execution times, target environment, revision if known, tools, and scope (selected IDs or scenario and exclusions).
- Aggregate `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, and `INCONCLUSIVE`. Show executed count and selected denominator separately from planned coverage. Summarize blockers, exclusions, inconclusive reasons, and cleanup or evidence limitations without adding per-case detail outside failures.
- For each failed case, record its `TC-*` ID, a short expected/observed mismatch, minimal reproduction context or handoff, and an optional local evidence location. Note earlier failures during retries without inflating final failure counts. Treat local evidence as unavailable to someone who only has the repository.
- Keep full step observations, expected and actual results, attempts, source case/requirement references, and evidence references local when safe to save.

Never store credentials, raw auth headers, cookies, customer data, unredacted screenshots/traces, or unnecessarily large binary files. Follow project evidence retention and Git ignore policies. If evidence cannot be safely stored, note the limitation instead of inventing evidence.

Reports are immutable historical records in principle: use a new RUN for later sessions, and preserve all attempts locally within a session. Reference the case source revision or recorded expected result so later case changes do not rewrite history.
