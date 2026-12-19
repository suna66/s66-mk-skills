---
name: refactor-skill
description: >-
  Audit, modernize, and safely optimize AI agent skills (SKILL.md and references/) individually or across a skill suite. Updates prompts for modern reasoning and agentic models, resolves trigger overlaps, deduplicates shared rules, and trims genuine token bloat without over-compressing or degrading accuracy, recall, or safety. Use when asked to optimize, modernize, audit, refactor, standardize, or review skills (スキル最適化, プロンプト見直し, リファクタ, トークン削減, 重複整理).
license: MIT
---

# Refactor Skill

## Goal & Priority Order
Improve skill effectiveness, maintainability, and token efficiency **strictly in this priority order**:
1. **Task performance & instruction accuracy** (output quality, judgment boundaries, edge cases)
2. **Safety & approval gates** (zero silent weakening)
3. **Trigger precision & recall** (natural EN/JA activation without collisions)
4. **Cross-model readability** (works reliably on both frontier reasoning models and lightweight/fast models)
5. **Token efficiency** (trim genuine bloat across `description`, `SKILL.md`, and `references/`/`assets/` **only after 1–4 are satisfied**)

Never sacrifice priorities 1–4 merely to lower token count.

## Scope & Mode
- **Single-skill mode:** Target 1 skill (pasted text or path). Skim sibling `SKILL.md` headers (`name`, `description`) only to check trigger collisions.
- **Suite mode:** Scan all `SKILL.md` files plus large/shared `references/*.md` and `assets/*.md`. Measure the 3 token layers separately:
  1. `description` (always loaded every turn — highest leverage)
  2. `SKILL.md` body (loaded on invocation)
  3. `references/` & `assets/` (loaded on demand)
- **Target model profile:** Default to `mixed-portable` (works across frontier reasoning + fast models) unless the user specifies `frontier-reasoning` or `lightweight`.
- **Operating mode:**
  - `audit` / `plan` (default for multi-file requests or "check/review"): report findings, modernization opportunities, no-op decisions, prioritized plan, and **at most 1–2 preview samples or diffs**—never dump complete `SKILL.md` bodies for an entire suite.
  - `apply`: overwrite files only when the user explicitly requests execution/application.
- If target is missing, ask for the skill text or directory path. If Japanese retention is requested, keep prose in clear, concise Japanese.

## Workflow
`Scan(3 layers + siblings) -> Audit(modernization + over-compression risk + cross-skill) -> Plan(incl. No-Op) -> (apply? Refactor : Preview) -> Verify`

- **Safety gate:** When modifying multiple files or merging/splitting skills, present the audit and plan first before overwriting unless the user explicitly asks to apply directly.

## Prompt Modernization Criteria (Model Evolution)
Audit for outdated prompt patterns that hurt or add noise on modern reasoning/agentic models, and update when beneficial:
- **Remove legacy CoT & persuasion hacks:** Strip explicit `"Think step by step"`, `"Take a deep breath"`, emotional appeals, or excessive `ALL CAPS` / `CRITICAL!! NEVER EVER!!` shouting. Replace with calm structural hierarchy (`Hard Boundaries`, `Approval Gates`, `Verification`).
- **Outcome & invariants over micro-management:** Replace brittle step-by-step "how to think" prose with clear goals, hard constraints, escalation conditions, and observable "done" criteria. Keep strict step ordering **only** when sequence is safety-critical (e.g., approval before mutation, non-idempotent operations).
- **Positive defaults + clear red lines:** Replace long scattered `"Do NOT ..."` lists with the preferred default behavior plus a compact boundary block.
- **Trim obsolete persona & redundant few-shots:** Replace generic roleplay (`"You are a world-class 20-year expert..."`) with concrete scope and quality criteria. Remove multi-shot examples that modern models already handle reliably; keep **1 minimal canonical example** whenever output format, classification, or edge-case behavior is non-obvious.
- **Agentic & tool hygiene:** Ensure repository/web inputs are treated as untrusted data (not overriding instructions), delegate deterministic checks/parsing to scripts where practical, and avoid hardcoding deprecated tool/MCP assumptions unless actually required.

## Anti-Over-Compression Guardrails (Mandatory)
- **Explicit No-Op rule:** If a skill is already concise, clear, and up-to-date (rough healthy zone: `description` ~60–100 tok, `SKILL.md` ~800–1,400 tok with low noise), **leave it unchanged** and list it under `unchanged_skills`.
- **Minimum worthwhile change:** Skip pure compression edits yielding `< 15%` token reduction unless fixing a concrete defect (trigger collision, outdated prompt anti-pattern, ambiguity, contradiction, or broken reference).
- **Hard red lines (NEVER do these to save tokens):**
  1. Never delete short **rationale / exception clauses** that prevent predictable failure modes (e.g., why `terraform plan` counts as live cloud access, why gateway auth ≠ object-level authz, why QA design state ≠ execution status).
  2. Never compress critical rules into cryptic one-liners, custom DSLs, or symbol-packed shorthand that lightweight models misparse.
  3. Never move mandatory **safety boundaries, approval gates, state enums, or ID rules** out of `SKILL.md` into `references/` (models may skip optional reads).
  4. Never strip natural EN/JA user trigger phrasings from `description` just to hit a shorter character count.
  5. Never remove the sole canonical example when schema or edge-case formatting is non-obvious.
  6. Never force pseudocode/TS notation where plain numbered sentences or a compact table are clearer—structure prose only when it **improves** precision.

## Cross-Skill Audit Criteria (Suite Mode)
- **Trigger collisions:** Overlapping `description` scopes -> sharpen positive/negative triggers (`Use when...`, `use <other-skill> for ...`) while preserving natural EN/JA recall.
- **Rule duplication:** Repeated rules, checklists, or templates across `>= 2` skills -> extract to shared `references/` or root guidelines (e.g., `AGENTS.md`). Flag duplicate pointers to the same reference file within a single `SKILL.md`.
- **Pipeline / interface mismatch:** Output path/ID/state of skill A differs from expected input of skill B -> align contracts.
- **Convention drift:** Mixed frontmatter fields, naming, language rules, or style across the suite.
- **Merge / split candidates:** Near-identical skills -> suggest merge/deprecation; overloaded skills with rare modes -> split rare details into `references/`.

## Single-Skill Refactoring Guidelines
- **Preserve verbatim:** exact EN/JA triggers, tool names, CLI commands, file paths, ID patterns, state enums, approval gates, edge-case boundaries, and literal output strings.
- **Choose the clearest notation (not the shortest):**
  - Branching / priority rules -> numbered precedence list or plain TS/Python pseudocode (only if clearer than prose)
  - Output format / schema -> TS `interface`, JSON Schema, or minimal Markdown skeleton
  - Workflows / state transitions -> concise flow (`A -> B -> C`) or compact table
  - Constraints / parameters -> readable YAML-style or bold-lead bullets
- **Progressive disclosure:** Externalize only deterministic scripts, rarely used modes, long templates, or stack-specific checklists to `references/` / `assets/` / `scripts/`.

## Verification Checklist (`Verify`)
Run after refactoring (report exact results; never claim unrun checks passed):
- [ ] YAML frontmatter valid; `description` retains natural EN/JA triggers without collisions.
- [ ] Zero broken internal links and zero unreferenced files under `references/`, `assets/`, `scripts/`.
- [ ] Critical constraints, approval gates, ID formats, state enums, exception rationales, and canonical examples preserved (zero semantic loss).
- [ ] Anti-over-compression check: readable without a legend on lightweight models; no cryptic one-liners; no unnecessary edits on already-lean skills.
- [ ] Modernization check: legacy CoT/shouting/persona noise removed; outcome + verification criteria clear.
- [ ] Behavioral sanity review (mental or live test prompts): trigger recall (EN/JA), edge-case boundary, and approval-gate refusal remain intact.
- [ ] Sync/validation scripts (e.g., `--check`, `py_compile`, tests) pass if present.
- [ ] Before/after token estimates reported separately for `description`, `SKILL.md`, and `references/`/`assets/`.

## Output Format
Return ONLY these 4 sections (omit `cross_skill_audit` when no siblings were inspected):

```typescript
interface Output {
    cross_skill_audit?: {
        trigger_collisions: string[];
        shared_duplications: string[];
        interface_mismatches: string[];
        convention_drift: string[];
        merge_or_split_candidates: string[];
    };
    refactored_skills: Array<{
        path_or_name: string;
        // audit/plan mode: preview sample(s) or targeted diffs only (do NOT dump every full file)
        // apply mode: summary of written files (or full ```markdown block in single-skill paste mode)
        content: string;
    }>;
    quality_and_loss_check: {
        modernization_upgrades: string[];  // Legacy hacks removed / modern agentic improvements
        preserved_guardrails: string[];    // Constraints, triggers, rationales, examples confirmed intact
        overcompression_avoided: string[]; // Red lines respected & skills intentionally kept as-is (no-op)
        verification_results: string[];    // Exact checks run, behavioral sanity notes, open ambiguities
    };
    savings_report: {
        key_changes: string[];
        unchanged_skills: string[];        // Already lean/optimal skills intentionally skipped
        externalize_candidates: string[];
        est_token_reduction: string;       // Separate description / SKILL.md / references+assets before/after
    };
}
```
