# Document structure
Suggested layout: `doc/design/README.md`, `architecture.md`, `components/`, `interfaces/`, `data/`, `diagrams/`, `decisions/`, `history/`, `implementation/pending.md`. Consolidate documents for small projects and do not create empty directories.
The README should include a navigation index, design scope, ID locations, and a specification mapping table (or link to `traceability.md` for larger projects).
Use headings such as `## DES-AUTH-001 Authentication strategy`. Keep IDs stable through renaming or relocation, and never reuse retired IDs. Check existing IDs before allocating new ones.
Each design section should include, as applicable, purpose, specification references, approach, contracts, dependencies, failure handling, and edge cases.
