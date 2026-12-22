# Design depth
- `docs/design/` is the **single authoritative SSOT** for current behavior, business rules, contracts, acceptance criteria, architecture, data models, and active ADRs. Preserve integrated `FR-*`/`NFR-*`/`AC-*` IDs alongside or under `DES-*` so `mk-implement`, `mk-qa`, and `mk-verify` can trace directly from `docs/design/`.
- L1 (default): system boundaries, architecture diagrams, main elements, external dependencies, and key data flows.
- L2 (default): feature/component responsibilities, observable behavior & business rules, acceptance criteria (`AC-*`), API inputs/outputs/errors, data models & integrity, state transitions, authentication/authorization boundaries, edge cases, and ADRs—organized modularly by feature/domain so downstream skills read only affected files.
- L3 (when needed or explicitly requested): complex algorithms, class/function contracts, concurrency, recovery, and low-level performance constraints.
- Clearly label assumptions where upstream requirements are silent. Ask about consequential unknowns. Ensure the authoritative design supports deriving implementation and QA test cases directly.
