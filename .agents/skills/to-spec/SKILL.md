---
name: to-spec
description: "Draft a testable microservice specification from agreed requirements or discussion; keep unresolved policy visible."
license: MIT
---

# Draft a microservice specification

Read supplied requirements, relevant OpenAPI/event contracts and existing conventions. Use [domain-modeling](../domain-modeling/SKILL.md) when terminology changes the behavior. Ask only correctness-critical gaps; [grilling](../grilling/SKILL.md) helps order dependent questions.

Write a local draft in the consuming project's existing location, or a user-named file. Include:

- Problem, actors and desired externally observable behavior.
- Contract operations, requirement revision and examples; success, permissions, errors and state effects as documented.
- Acceptance criteria that can be checked independently, plus data ownership and cleanup.
- Relevant integration boundaries, consistency guarantees, compatibility constraints and explicit unknowns.
- Scope exclusions and source paths/links; observed behavior is not agreement.

Keep unconfirmed proposals separate. Do not invent SLA, retries, business policy or Zephyr approval. Existing sources can settle boundaries without a new approval round. Use [to-tickets](../to-tickets/SKILL.md) only when splitting implementation is useful. Publishing an issue or changing a contract requires explicit authorization; drafting does not grant it.

[MIT license](../../../LICENSE).
