# Review checklist
- [ ] All in-scope requirements, behavior, contracts, and acceptance criteria (`FR-*`/`AC-*`) are integrated cleanly into `docs/design/` alongside `DES-*` IDs (no spec file paths or links).
- [ ] Architecture diagrams, component responsibilities, API/data contracts, cross-cutting constraints, boundaries, and dependencies are consistent.
- [ ] Essential authentication, authorization, and data protection are not omitted.
- [ ] Changes were impact-assessed and applied only after user approval.
- [ ] The `CHG-*` history record lists exact affected design IDs, `FR-*`/`AC-*` IDs, and design file paths so `mk-implement` and `mk-qa` can target only affected sections; no implementation pending index is generated.
- [ ] Implementation history is not duplicated outside Git.
- [ ] Diagram meaning is explained in Markdown and syntax checked when possible.
- [ ] Discrepancies and open decisions are explicitly documented.
