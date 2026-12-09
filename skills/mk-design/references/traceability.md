# Traceability
- Use existing specification IDs where available. Otherwise refer to specification-relative file paths and headings. Disambiguate duplicate headings using their parents.
- Maintain a table with `Specification reference | Design ID | Design file | Notes` in README or traceability.md.
- Allow many-to-many mappings. On design removal, inspect related requirements and change history.
- Report uncovered requirements, duplicate design IDs, orphaned design sections, and broken references. Static checks cannot guarantee semantic consistency.
