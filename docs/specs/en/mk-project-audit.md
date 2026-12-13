# mk-project-audit Draft Specification

## Problem Statement
- Verification of directory structure, coding conventions, Git management, configuration, and sensitive information tends to rely on individual knowledge and is prone to omissions.
- Objective: Inspect project structure and development environment health, and in particular detect issues that could lead to sensitive information leaks early and remediate them safely.

## Scope & Assumptions
- Targets: Node.js/TypeScript, Python, Go, Rust, Git, CI/CD, Docker, README/AGENTS.md, environment variables, and configuration.
- Out of Scope: Dependency package vulnerability and license investigation (mk-dependency-audit), executing production secret rotation, unauthorized Git history rewriting.

## Use Cases & Workflows
### UC-001 Project Audit
1. Inspect the structure, configuration, Git-tracked files, ignore rules, tests, CI, and conventions under the current directory.
2. Apply secret scanning to current files (target scope including both Git-tracked and untracked files) without inspecting past Git history, and classify findings without displaying secret values.
3. Check directory responsibilities, Lint/Format/type checking, reproducibility, artifact management, and README/AGENTS.md consistency.
4. Report severity, evidence, and proposed fixes.
### UC-002 Fix
1. Check the `fix` targets and existing working tree changes.
2. Apply minimal changes to permitted `.gitignore`, configurations, formatting, etc.
3. Report the diff and verification results. For secret-related findings, limit actions to proposing fixes; do not revoke credentials or alter history. Directory moves require individual approval.
### UC-003 Re-verification
- Re-inspect existing PAUD IDs (preserving any legacy AUDIT IDs if present) and record them as Fixed (`修正済`) / Unfixed (`未修正`) / New (`新規`) / Suspected (`疑い`) / Unverified (`未検証`).

## Requirements
### Functional Requirements
- FR-001 [Proposed] Detect languages, directories, build/test/CI setups, and README/AGENTS.md under the current directory.
- FR-002 [Proposed] Propose maintainability risks such as file/directory responsibility separation, naming, circular dependencies, duplication, and oversized files with supporting evidence.
- FR-003 [Finalized] Run static checks prioritizing existing conventions and configurations such as ESLint/Prettier, Ruff/mypy, gofmt/go vet, and rustfmt/Clippy. If conventions are lacking, only propose them and do not add configurations without permission.
- FR-004 [Proposed] Detect hardcoded passwords, API keys, private keys, tokens, authenticated URLs, etc., and mask their values.
- FR-005 [Proposed] Compare `.gitignore` against actual Git tracking status to detect tracking risks for environment files, build artifacts, caches, and key files.
- FR-006 [Finalized] Secret scanning targets only current files and does not scan past Git history. Explain the possibility of remnants in history as a cautionary note.
- FR-007 [Proposed] Inspect environment variable samples, Secrets management policies, log output, and permissions or accidental exposure of configuration files.
- FR-008 [Proposed] Check CI/CD for missing tests, Lint, type checking, secret scanning, permission settings, and reproducibility.
- FR-009 [Proposed] Verify consistency between descriptions in README, AGENTS.md, and docs/spec and actual directories and commands.
- FR-010 [Finalized] Provide 4 modes—audit/plan/fix/verify—and modify the approved scope in `fix`. However, when secrets are detected, limit actions to presenting code fix proposals and do not auto-modify. Directory moves also require individual approval.
- FR-011 [Proposed] Record evidence, priority, countermeasures, status, and unverified items in `docs/audit/project-audit.md`.
- FR-012 [Finalized] When secrets are detected, indicate the need for revocation/rotation, history checks, and impact investigation, but do not output secret values.
### Non-Functional Requirements
- NFR-001 [Proposed] In audit/verify, operate primarily read-only by default, performing no modifications, deletions, or Git history alterations.
- NFR-002 [Proposed] Never send actual secret values to chat, reports, or external services.
- NFR-003 [Finalized] Distinguish "Confirmed / Suspected / Unverified" (`確定`/`疑い`/`未検証`) to account for false positives.

## Data, State & Interfaces
- Inputs: Root path, mode, target areas, internal conventions, permitted scan scope.
- Outputs: Audit report, change diff, re-verification results.
- Status: Open (`未対応`) / Proposed (`提案済`) / Fixed (`修正済`) / Re-verified (`再検証済`) / Deferred (`対応保留`).

## Key Points
- [Proposed] Check separately whether a file is in `.gitignore` and whether it is already tracked by Git.
- [Proposed] Use `git ls-files`, `git check-ignore`, Gitleaks, etc., according to purpose. Do not scan Git history, and explicitly state the scan scope of current files.
- [Proposed] Do not judge directory structure preferences as right or wrong; evaluate consistency with existing architecture and migration cost.

## Notes
- Secret scanning has false positives and false negatives. Do not copy secret values into verification logs.
- Even if secrets are removed from Git history, revoking already-leaked credentials may still be necessary.
- Simply adding a pattern to `.gitignore` does not untrack already-tracked files.
- Auto-formatting and directory moves expand diffs and therefore require user approval and regression verification.

## Acceptance Criteria
- AC-001 (FR-004/005): When dummy credentials exist in a tracked configuration file, report the file location and tracking status without displaying the values.
- AC-002 (FR-005): Can detect files that are still tracked by Git even after being added to `.gitignore`.
- AC-003 (FR-006/012): Explicitly state that only current files are scanned and Git history is not scanned. When secrets are detected, present a fix proposal without displaying secret values.
- AC-004 (FR-003): Respect existing Lint/Format configurations and report unexecutable checks as not executed.
- AC-005 (FR-010/011): `audit` makes no changes, `fix` modifies only the approved scope, and `verify` can compare results.

## Questions & Confirmations
- [x] Q-001 [High] What should the Git history scan scope be? (A: Current files only, B: Full history, C: Phased / Recommended: C. Confirm scale and sensitivity / Impact: FR-006)
    - A: Current files only
- [x] Q-002 [High] What automatic fixes should be permitted when secrets are found? (Recommended: Up to code fix proposals. Credential revocation and history alteration require individual approval / Impact: FR-010/012)
    - Up to code fix proposals is fine.
- [x] Q-003 [Medium] Should coding conventions prioritize existing configurations and only propose additions when lacking? (Recommended: Yes / Impact: FR-003)
    - Yes
- [x] Q-004 [Medium] Should directory restructuring be limited to audit targets, with moves requiring individual approval? (Recommended: Yes / Impact: FR-002/010)
    - Yes

## Decisions
- Q-001: Secret scanning targets current files only. Git history is out of scope.
- Q-002: When secrets are detected, limit actions to presenting code fix proposals. Do not auto-modify.
- Q-003: Coding conventions prioritize existing configurations. Only propose when lacking.
- Q-004: Directory restructuring is limited to auditing and proposals. Moves require individual approval.

## Common Operational Rules
- Execution modes: `audit` (default, read-focused), `plan` (change plan), `fix` (modify approved scope), `verify` (re-inspect).
- `fix` is triggered by an explicit user request to fix, and organizes the pre-change diff, impact, and verification method beforehand. "Decide for me" (`決めて`) is a delegation of low-risk choices and is not treated as blanket approval for credential rotation, Git history alteration, production deployment, or breaking Major updates.
- Audit target defaults to the current directory, detecting each project in a monorepo. Do not unnecessarily read huge build artifacts, dependencies, or secret values.
- Confirm execution environment and internal rules before sending dependency info over external networks, installing tools, modifying lockfiles, or running scripts. Verify that audit tools themselves have no side effects.
- Distinguish executed checks, unexecuted checks, data sources used, inspection timestamps, and unverified items. Zero findings is not proof of safety.
- Attach an ID in `PAUD-001` format, severity (P0–P3), evidence (file path/line/tool without secret values), impact, recommended countermeasure, and status to each audit item.
- Report pre/post-fix diffs, build/test/re-audit results, residual risks, and rollback methods. Check existing working tree changes before modifying, and do not overwrite unrelated changes.

## Original Request
User request: Design two Skills that investigate vulnerabilities, modernization, project structure, coding conventions, sensitive information, and Git management for projects in Node.js, Python, Go, Rust, etc., and perform remediation and re-verification as needed.
