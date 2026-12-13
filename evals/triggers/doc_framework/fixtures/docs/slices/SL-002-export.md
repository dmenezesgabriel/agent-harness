# SL-002 — CSV export from CLI

Milestone: Export · State: open · Depends on: SL-001 · Closes: —

## Outcome

A user runs `app export --csv` and gets a valid CSV file.

## Demo

1. Run `app export --csv > out.csv` and verify headers and rows.

## Tasks

- [x] T1 — Formatter module. After this task: unit tests pass.
- [ ] T2 — CLI flag wiring. After this task: `app export --csv` writes CSV.
