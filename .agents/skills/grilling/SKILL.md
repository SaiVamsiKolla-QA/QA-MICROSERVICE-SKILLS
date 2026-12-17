---
name: grilling
description: "Clarify material unresolved microservice design or workflow decisions in dependency order when the user asks to stress-test a plan."
license: MIT
---

# Clarify dependent decisions

Inspect available requirements and project facts first. Ask the user for choices only they can make, not facts discoverable in files. State alternatives and material tradeoffs without proposing undocumented business policy as a default.

For API requirements, follow one consumer action from provider inputs, identity, ownership and initial state through validation boundaries, lifecycle changes and downstream effects. Probe only relevant failure paths, including consistency deadlines, timeout, retry safety and recovery. Ask one focused question at a time. Cite evidence for a suggested interpretation. Return confirmed decisions as observable acceptance criteria alongside separate assumptions and open questions. For other work group independent questions per round. Ask prerequisite questions before the decisions they unblock. Preserve answered questions; do not ask them again. A pending answer is not approval, regardless of elapsed time. Continue unrelated useful work while dependent decisions wait.

Stop when the requested scope is clear or name the specific remaining blocker. No exhaustive interview is needed for routine fixture choices. This skill alone changes no policy or external system.

On a separate request use grill-with-docs to record agreed domain terms, or [to-questionnaire](../to-questionnaire/SKILL.md) when another stakeholder holds the missing information.

[MIT license](../../../LICENSE).
