# Design depth
- `docs/spec/` owns observable behavior, business rules, API contracts, state transitions, and acceptance criteria (`FR`/`NFR`/`UC`/`AC`). Do **not** duplicate or restate them here—reference stable spec IDs instead.
- L1 (default): system boundaries, architecture diagrams, main elements, external dependencies, and key data flows.
- L2 (default, structural only): component responsibilities, high-level data models, cross-cutting constraints, authentication/authorization boundaries, and ADRs.
- L3 (opt-in only, when explicitly requested as a deliverable): complex algorithms, class/function contracts, concurrency, recovery, and low-level performance constraints.
- Clearly label assumptions where specifications are silent. Ask about consequential unknowns.
