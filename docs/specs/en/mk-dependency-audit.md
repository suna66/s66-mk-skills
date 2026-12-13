# mk-dependency-audit Draft Specification

## Problem Statement
- Procedures for vulnerability investigation, modernization, and compatibility verification differ by language and package manager, making continuous maintenance labor-intensive.
- Objective: Visualize dependency risks with supporting evidence and support updates and re-verification within a safe scope.

## Scope & Assumptions
- Targets: Node.js (npm/pnpm/Yarn), Python (pip/Poetry/uv/Pipenv, etc.), Go, Rust, Docker images, runtimes, and related CI configurations.
- Distinguish monorepos, multiple lockfiles, direct/indirect dependencies, and dev/production dependencies.
- Out of Scope: Application-specific business logic audits, secret detection (handled by mk-project-audit), final legal determinations, production deployment.

## Use Cases & Workflows
### UC-001 Audit
1. Discover manifests, lockfiles, and runtime specifications under the current directory, and determine package managers and project boundaries.
2. Before performing external communication, confirm with the user and verify tool availability and communication conditions, then investigate known vulnerabilities, update candidates, support status, and licenses.
3. Report findings with evidence and remediation priority. Mark unexecutable checks as unverified.
### UC-002 Fix
1. Based on `fix` instructions, classify change candidates into Patch/Minor/Major, vulnerability fixes, and compatibility risks.
2. Present the change scope and risks, and update within the approved scope.
3. Verify lockfile/manifest consistency, build, type checking, tests, and re-scanning, and record remaining issues.
### UC-003 Re-verification
- Track previous DAUD IDs (preserving any legacy AUDIT IDs if present) and compare Resolved / Unresolved / New / Unverifiable.

## Requirements
### Functional Requirements
- FR-001 [Proposed] Automatically detect targets from `package.json`, lockfiles, `pyproject.toml`, `requirements`, `go.mod`/`go.sum`, `Cargo.toml`/`Cargo.lock`, `Dockerfile`, etc.
- FR-002 [Proposed] Identify the actual package manager and do not inadvertently modify lockfiles with a different manager.
- FR-003 [Finalized] In addition to available local tools such as npm/pnpm audit, pip-audit, govulncheck, and cargo-audit, obtain prior approval for external communication and cross-check actual resolved versions against OSV.dev and the NVD CVE API, recording sources, IDs, affected packages, fixed versions, and coverage constraints in the `## Vulnerability Database Cross-Check` (`## 脆弱性データベース照合`) section and in findings.
- FR-004 [Proposed] Investigate latest stable versions, Patch/Minor/Major differences, deprecations, EOL, discontinued updates, and runtime compatibility. Mark as unknown when public information cannot be obtained.
- FR-005 [Proposed] Propose remediation priority considering production/dev dependency, direct/indirect dependency, reachability, exposure scope, and fixability.
- FR-006 [Finalized] Investigate OSS licenses, NOTICE files, terms of use, and whether Enterprise/employee-count restrictions exist to the extent verifiable, and explicitly state unverified conditions. Internal license policies must be provided as explicit input; if not provided, defer acceptability judgment.
- FR-007 [Proposed] Check staleness and consistency of Docker base images, runtime versions, and version specifications in CI.
- FR-008 [Proposed] Provide 4 modes: audit/plan/fix/verify.
- FR-009 [Finalized] In `fix`, treat Patch, Minor, and Major as update candidates. However, confirm per target whether to execute Major updates, and update only approved dependencies and lockfiles. Run build, tests, and re-audit after changes. Explicitly state any verifications that cannot be executed.
- FR-010 [Finalized] Output the report to `docs/audit/dependency-audit.md`, preserving past DAUD IDs (and any legacy AUDIT IDs in existing reports) and fix statuses. Maintain a single latest report file in principle, saving history separately only when needed.
- FR-011 [Proposed] Perform alternative local checks when offline or when tools are not installed, and explicitly note the lack of freshness in vulnerability information.
### Non-Functional Requirements
- NFR-001 [Proposed] In default `audit`, do not rewrite dependencies, configurations, or Git history.
- NFR-002 [Proposed] Do not record secret values in logs or reports, and identify external communications in advance.
- NFR-003 [Proposed] In large monorepos, split targets and explicitly state time, failures, and unverified areas.

## Data, State & Interfaces
- Inputs: Project root, mode, target subprojects, permitted update scope, network/tool usage policy.
- Outputs: Markdown audit report, list of modified files, executed verification commands and results.
- Status: Open (`未対応`) / Planned (`計画中`) / Fixed (`修正済`) / Re-verified (`再検証済`) / Judgment Pending (`判定保留`).

## Key Points
- [Proposed] Use actual resolved versions in lockfiles, not just manifests, as the baseline.
- [Proposed] Prioritize security fixes for updates, and always confirm individually whether to execute Major updates.
- [Proposed] Display CVSS severity and remediation priority separately.

## Notes
- The latest version of a package is not necessarily safe or compatible.
- Communication and authentication to vulnerability databases, registries, and private dependencies vary by environment.
- Consider the possibility that tool installation or update commands may execute project scripts.
- Do not make automated final legal determinations on license terms.

## Acceptance Criteria
- AC-001 (FR-001/002): In a mixed Node+Python repository, recognize dependencies for both and audit without modifying lockfiles.
- AC-002 (FR-003/005): Known vulnerability detection results include ID, impact scope, information source, and priority.
- AC-003 (FR-004/011): In an offline environment, report that the latest information could not be verified and do not conclude safety.
- AC-004 (FR-008/009): `audit` makes no changes, `fix` performs only permitted updates, Major updates are executed only after individual approval, and changes and verification results are reported.
- AC-005 (FR-010): Can track the status of existing DAUD IDs during re-verification.

## Questions & Confirmations
- [x] Q-001 [High] Permit external communication by default? (Recommended: Check internal regulations, and confirm in advance when unverified / Impact: FR-003/004/006)
    - Please operate with prior confirmation.
- [x] Q-002 [High] What should the automatic update scope of `fix` be? (A: Patch only, B: Patch+Minor, C: Including Major / Recommended: B. However, confirm breaking changes / Impact: FR-009)
    - C is good, but require confirmation of whether to proceed or not for Major updates.
- [x] Q-003 [Medium] Should license acceptability rules take internal policy as input? (Recommended: Provide explicitly, and defer judgment if unspecified / Impact: FR-006)
    - Provide explicitly, and defer judgment if unspecified.
- [x] Q-004 [Medium] Should reports manage history in a single file or save by execution timestamp? (Recommended: 1 latest file + history when needed / Impact: FR-010)
    - 1 latest file + history needed

## Decisions
- Q-001: Confirm external communication with the user before execution.
- Q-002: Include Patch/Minor/Major as update targets, but confirm execution of Major updates individually.
- Q-003: Take internal license policy as explicit input, and defer acceptability judgment if unspecified.
- Q-004: Maintain 1 latest report file in principle, saving history only when needed.

## Common Operational Rules
- Execution modes: `audit` (default, read-focused), `plan` (change plan), `fix` (modify approved scope), `verify` (re-inspect).
- `fix` is triggered by an explicit user request to fix, and organizes the pre-change diff, impact, and verification method beforehand. "Decide for me" (`決めて`) is a delegation of low-risk choices and is not treated as blanket approval for credential rotation, Git history alteration, production deployment, or breaking Major updates.
- Audit target defaults to the current directory, detecting each project in a monorepo. Do not unnecessarily read huge build artifacts, dependencies, or secret values.
- Confirm execution environment and internal rules before sending dependency info over external networks, installing tools, modifying lockfiles, or running scripts. Verify that audit tools themselves have no side effects.
- Distinguish executed checks, unexecuted checks, data sources used, inspection timestamps, and unverified items. Zero findings is not proof of safety.
- Attach an ID in `DAUD-001` format, severity (P0–P3), evidence (file path/line/tool without secret values), impact, recommended countermeasure, and status to each audit item.
- Report pre/post-fix diffs, build/test/re-audit results, residual risks, and rollback methods. Check existing working tree changes before modifying, and do not overwrite unrelated changes.

## Original Request
User request: Design two Skills that investigate vulnerabilities, modernization, project structure, coding conventions, sensitive information, and Git management for projects in Node.js, Python, Go, Rust, etc., and perform remediation and re-verification as needed.
