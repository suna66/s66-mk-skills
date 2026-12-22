# Design principles
- `docs/spec/` captures upstream requirements and change requests; `docs/design/` integrates approved requirements into the **single authoritative current-state SSOT** (behavior, contracts, AC, and structure) and issues `CHG-*` diff records for downstream skills. Do not silently distort requirement intent—confirm ambiguities or conflicts first.
- Inspect existing code when relevant. If code and design disagree, report both with evidence and ask the user which should be authoritative.
- Keep `docs/design/` modular by feature/domain without unnecessary abstractions or excessive splitting. Prioritize observable behavior, AC, contracts, responsibilities, boundaries, and failure behavior.
- Create ADRs only for consequential technology or architecture decisions, including alternatives, rationale, tradeoffs, and design IDs.
- Do not expand into dedicated CI/CD, monitoring, deployment, or security design unless explicitly requested.
