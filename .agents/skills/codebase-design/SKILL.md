---
name: codebase-design
description: "Design microservice module interfaces or test boundaries when observed coupling or testability problems justify a change."
license: MIT
---

# Design interfaces around observed behavior

Read the relevant call sites, tests and contract. Identify the concrete difficulty before adding abstraction. Preserve the project's domain vocabulary: service, API, module and boundary can each be the correct term.

Prefer a small interface that hides useful complexity over pass-through layers. Describe inputs, outputs, ordering, failure modes and ownership, not just a type signature. Ask whether removing a helper would duplicate complexity across callers or simply remove indirection.

Separate business computation from transport or external I/O where it solves the observed problem. Reuse dependency injection already present; do not introduce a generic client hierarchy for one call site. For a consequential interface choice, compare a small number of alternatives by caller complexity, compatibility, failure diagnosis and testability.

Output the selected interface, tradeoffs and behavior-preserving checks. Product side effects are legitimate when explicit and testable. [tdd](../tdd/SKILL.md) can verify a changed interface; [domain-modeling](../domain-modeling/SKILL.md) handles terminology conflicts.

[MIT license](../../../LICENSE).
