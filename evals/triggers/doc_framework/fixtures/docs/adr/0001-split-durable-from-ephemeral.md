---
status: accepted
date: 2026-01-10
---

# ADR-0001 — Split durable decisions from ephemeral build evidence

## Context and Problem Statement

Keep durable decisions in `docs/adr/` and `docs/architecture.md`, and delete ephemeral slice PRDs on ship.

## Decision Outcome

Chosen option: split by lifetime.

### Consequences

- Good, because durable docs do not rot.
