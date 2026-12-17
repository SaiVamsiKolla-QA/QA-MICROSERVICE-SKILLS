---
name: domain-modeling
description: "Clarify microservice domain terms, service ownership and important design decisions when terminology is ambiguous."
license: MIT
---

# Clarify domain language

Read the relevant glossary and requirements if present. Distinguish domain meaning, agreed policy and current implementation. Surface overloaded terms using concrete API/event examples; do not rename a domain concept solely to match a preferred architecture vocabulary.

Record agreed definitions in the consuming project's existing glossary only when needed. Keep terms, meaning, examples and source together. A glossary is not a substitute for an OpenAPI contract or approved policy. Keep unresolved alternatives visible.

Record an ADR only for a consequential, non-obvious tradeoff that future maintainers need to understand. Include context, alternatives, decision status, consequences and source. Draft proposed decisions as proposed; do not turn discussion into agreed policy.

[grilling](../grilling/SKILL.md) can clarify dependent questions; [to-spec](../to-spec/SKILL.md) captures observable acceptance criteria after terminology is settled. Create no empty glossary, map or ADR scaffold.

[MIT license](../../../LICENSE).
