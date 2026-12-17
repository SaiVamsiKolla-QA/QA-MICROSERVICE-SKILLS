---
name: triage
description: Classify an incoming microservice bug report or feature request and prepare a local actionable brief; use QA failure triage for observed API test runs.
license: MIT
---

# Triage an incoming request

Read the supplied report, relevant prior discussion and contract. Check for an existing implementation or duplicate before recommending new work. An incoming claim is evidence to investigate, not an agreed requirement.

For a bug, attempt an authorized minimal reproduction. Use [qa-api-failure-triage](../qa-api-failure-triage/SKILL.md) for API-run classification or [bug-hunter](../bug-hunter/SKILL.md) for a reported product bug. Use [diagnosing-bugs](../diagnosing-bugs/SKILL.md) for intermittent or performance regressions. For a feature, separate proposed behavior from existing policy and ask only decisions that change readiness, using [grilling](../grilling/SKILL.md) when needed.

Draft a local brief with current/desired behavior, sources, reproduction evidence, acceptance criteria, scope and unknowns. Recommend ready, needs information or not actionable with evidence; do not force an unsupported classification. Preserve original IDs and content. A brief cannot override an agreed contract or confer approval on a proposed Zephyr case.

Existing tracker labels are optional context, not a setup prerequisite. Do not post, label, close, assign or reject an external issue without authorization. Ready work can use [to-tickets](../to-tickets/SKILL.md) if it needs splitting or [implement](../implement/SKILL.md) if already scoped.

[MIT license](../../../LICENSE).
