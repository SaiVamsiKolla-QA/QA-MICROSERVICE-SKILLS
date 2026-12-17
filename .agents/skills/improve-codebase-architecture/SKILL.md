---
name: improve-codebase-architecture
description: "Investigate requested microservice architecture or testability friction and propose scoped behavior-preserving improvements."
license: MIT
---

# Investigate architecture friction

Scope exploration to the user's pain point or evidenced maintenance hot spot. Read relevant contracts, call sites, tests and decisions. Use [codebase-design](../codebase-design/SKILL.md) for interface tradeoffs, keeping the project's service terminology.

Identify concrete friction: scattered ownership, difficult failure diagnosis, duplicated business logic or an inaccessible test boundary. For each supported candidate give source locations, observed cost, smallest improvement, compatibility implications and validation. Distinguish evidence from speculation; no candidates is valid.

Use a small diagram only when it clarifies dependencies. A visual report is optional, and no CDN, browser, report system or architectural rewrite is required. Existing ADRs constrain proposals; explain why any reconsideration is warranted.

Present the proposed scope before implementing a consequential redesign. A review request alone does not authorize a refactor. Use [to-spec](../to-spec/SKILL.md) for a substantial agreed change or [implement](../implement/SKILL.md) for an authorized small one.

[MIT license](../../../LICENSE).
