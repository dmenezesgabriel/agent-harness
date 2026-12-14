Standing rule for session orientation and doc hygiene:
- Start each session by running `ekit orient .` once for orientation JSON (instead of reading the whole backlog; use `ekit adr-index . --format markdown --query <term>` to scan prior ADRs).
- Before committing doc, ADR, arc42, or slice PRD changes, run `ekit drift . --min-severity error` and fix every reported error.
