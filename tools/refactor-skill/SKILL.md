---
name: refactor-skill
description: >-
  Audit, refactor, and compress AI agent skills (SKILL.md and references/) individually or across a skill suite to reduce token bloat, resolve trigger overlaps, deduplicate shared rules, and improve instruction precision without degrading recall or safety. Use when asked to optimize, compress, audit, refactor, standardize, or review skills (スキル最適化, リファクタ, トークン削減, 重複整理).
license: MIT
---

# Refactor Skill

## Goal
`optimize(skill_suite)`: reduce token cost across always-loaded (`description`), invoked (`SKILL.md`), and on-demand (`references/`, `assets/`) layers while preserving recall, safety gates, and instruction-following precision—including for smaller models.

## Scope & Mode
- **Single-skill mode:** Target 1 skill (pasted text or path). If siblings exist, skim sibling `SKILL.md` headers (`name`, `description`) only to check trigger collisions.
- **Suite mode:** Scan all `SKILL.md` files in the target directory plus large/shared `references/*.md` and `assets/*.md`. Measure the 3 token layers separately:
  1. `description` (always loaded every turn — highest leverage)
  2. `SKILL.md` body (loaded on invocation)
  3. `references/` & `assets/` (loaded on demand)
- **Operating mode:**
  - `audit` / `plan` (default for multi-file requests or "check/review"): report findings, prioritized plan, and **at most 1–2 preview samples or diffs**—never dump complete `SKILL.md` bodies for an entire suite.
  - `apply`: overwrite files only when the user explicitly requests execution/application.
- If target is missing, ask for the skill text or directory path. If Japanese retention is requested, keep prose in telegraphic Japanese (体言止め・簡潔文).

## Workflow
`Scan(3 layers + siblings) -> Audit(single + cross-skill) -> Plan -> (apply? Refactor : Preview) -> Verify`

- **Safety gate:** When modifying multiple files or merging/splitting skills, present the audit and plan first before overwriting unless the user explicitly asks to apply directly.

## Cross-Skill Audit Criteria (Suite Mode)
- **Trigger collisions:** Overlapping `description` scopes -> sharpen positive/negative triggers (`Use when...`, `use <other-skill> for ...`) without stripping natural EN/JA user phrasings needed for recall.
- **Rule duplication:** Repeated rules, checklists, or templates across `>= 2` skills -> extract to shared `references/` or root guidelines (e.g., `AGENTS.md`). Also flag duplicate pointers to the same reference file within a single `SKILL.md`.
- **Pipeline / interface mismatch:** Output path/ID/state of skill A differs from expected input of skill B -> align contracts.
- **Convention drift:** Mixed frontmatter fields, naming, language rules, or prose-vs-structured style across the suite.
- **Merge / split candidates:** Near-identical skills -> suggest merge/deprecation; overloaded skills with rare modes -> split rare details into `references/`.

## Single-Skill Refactoring Rules

```typescript
function refactor(section: SkillSection): CompressedSection {
    // 1. Strip noise safely
    remove(filler, politeness, generic_background, redundant_articles);
    preserve_verbatim(
        exact_triggers_en_and_ja, tool_names, cli_commands,
        file_paths, id_patterns, state_enums, approval_gates,
        edge_case_boundaries, literal_output_strings
    );
    // Keep short "why/exception" notes where removing them could cause misinterpretation
    // (e.g., read-only exemptions, "plan also calls cloud API", "gateway auth != object authz").

    // 2. Structure prose with plain LLM-native notation (avoid cryptic shorthand)
    if (section.type === "logic | branching | priority")  return toShortRulesOrPseudocode("plain TS | Python | numbered list");
    if (section.type === "output_format | schema")        return toSchema("TS interface | JSON Schema");
    if (section.type === "workflow | state_transition")   return toGraph("A -> B -> C | compact table");
    if (section.type === "rules | constraints | params")  return toKeyValueBullets("YAML-style, readable English");

    // 3. Readability & safety constraints
    forbid(custom_dsl, cryptic_abbreviations, symbol_packed_one_liners_for_critical_rules);
    assert(zero_semantic_loss);
}
```

## Progressive Disclosure & Bloat Rules
Keep **core safety boundaries, approval gates, state enums, and ID rules inline inside `SKILL.md`** so models (especially smaller ones) cannot miss them by forgetting to open a reference file.

Externalize only:
- Deterministic parsing/validation/formatting -> shell or Python script (1-line command).
- Rarely triggered modes, long templates, or stack-specific checklists -> `references/<topic>.md` / `assets/`.
- Multiple few-shot examples -> keep max 1 minimal example inline; move rest to `references/`.

Do not over-compress already-lean files when readability risk outweighs token savings.

## Verification Checklist (`Verify`)
Run after refactoring (report exact results; never claim unrun checks passed):
- [ ] YAML frontmatter valid; `description` retains natural EN/JA triggers without collisions.
- [ ] Zero broken internal links and zero unreferenced files under `references/`, `assets/`, `scripts/`.
- [ ] Critical constraints, approval gates, ID formats, state enums, and exception boundaries match before vs. after.
- [ ] Sync/validation scripts (e.g., `--check`, `py_compile`, skill tests) pass if present.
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
    loss_check: string[]; // Preserved constraints/triggers/edge cases + verification results + ambiguities
    savings_report: {
        key_changes: string[];
        externalize_candidates: string[];
        est_token_reduction: string; // Separate description / SKILL.md / references+assets before/after
    };
}
```
