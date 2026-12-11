#!/usr/bin/env python3
"""Synchronize docs/artifact-dictionary.md into each skill's references/artifact-dictionary.md."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

GENERATED_HEADER = (
    "<!-- AUTO-GENERATED from docs/artifact-dictionary.md by "
    "tools/sync-artifact-dictionary/sync_artifact_dictionary.py.\n"
    "     Do not edit this copy directly; edit docs/artifact-dictionary.md and re-run the sync script. -->\n\n"
)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def build_synced_content(source_path: Path) -> str:
    raw = source_path.read_text(encoding="utf-8")
    normalized = raw.replace("\r\n", "\n").rstrip("\n") + "\n"
    return GENERATED_HEADER + normalized


def discover_skills(skills_dir: Path) -> list[Path]:
    return sorted(
        p for p in skills_dir.iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    )


def sync(
    source_path: Path,
    skills_dir: Path,
    *,
    check: bool = False,
    dry_run: bool = False,
) -> int:
    if not source_path.is_file():
        print(f"ERROR: canonical dictionary not found: {source_path}", file=sys.stderr)
        return 2
    if not skills_dir.is_dir():
        print(f"ERROR: skills directory not found: {skills_dir}", file=sys.stderr)
        return 2

    expected = build_synced_content(source_path)
    skills = discover_skills(skills_dir)
    if not skills:
        print(f"ERROR: no skills with SKILL.md found under {skills_dir}", file=sys.stderr)
        return 2

    out_of_sync: list[Path] = []
    updated = 0
    unchanged = 0

    for skill_dir in skills:
        target = skill_dir / "references" / "artifact-dictionary.md"
        current = target.read_text(encoding="utf-8").replace("\r\n", "\n") if target.is_file() else None
        if current == expected:
            unchanged += 1
            continue

        if check:
            out_of_sync.append(target)
        elif dry_run:
            action = "UPDATE" if current is not None else "CREATE"
            print(f"[dry-run] {action}: {target}")
            updated += 1
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(expected, encoding="utf-8", newline="\n")
            action = "UPDATED" if current is not None else "CREATED"
            print(f"{action}: {target}")
            updated += 1

    if check:
        if out_of_sync:
            for path in out_of_sync:
                print(f"OUT OF SYNC: {path}", file=sys.stderr)
            print(
                f"Check failed: {len(out_of_sync)} of {len(skills)} skill dictionaries are out of sync.",
                file=sys.stderr,
            )
            return 1
        print(f"OK: all {len(skills)} skill artifact dictionaries are in sync.")
        return 0

    mode = "dry-run" if dry_run else "sync"
    print(f"Done ({mode}): {updated} updated, {unchanged} unchanged (total {len(skills)} skills).")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    root = repo_root()
    parser = argparse.ArgumentParser(
        description="Sync docs/artifact-dictionary.md into skills/*/references/artifact-dictionary.md."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=root / "docs" / "artifact-dictionary.md",
        help="Path to the canonical artifact dictionary Markdown file.",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=root / "skills",
        help="Path to the skills directory.",
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--check",
        action="store_true",
        help="Verify all skill copies match the canonical file without writing (exits 1 if out of sync).",
    )
    group.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without writing files.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    return sync(args.source, args.skills_dir, check=args.check, dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
