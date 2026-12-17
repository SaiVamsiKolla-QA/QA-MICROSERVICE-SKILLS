# Project skills

## Optional QA advisor

- [ask](ask/SKILL.md) — Describe the testing problem and get one verified next step. Invoke any specialist directly when the goal is clear.

## QA (11)

Choose one primary skill. Context skills support onboarding, stale facts, focused selection and handoffs; neither is mandatory before every edit.

| Specialist | Use for | Inputs → result | Switch when |
|---|---|---|---|
| [ai-qa-review](ai-qa-review/SKILL.md) | Can we trust a passing suite? | Risk sample, rules and runs → assertion findings and release gaps | Specific Playwright file → qa-playwright-api-review |
| [api-testing](api-testing/SKILL.md) | What scenarios or regressions matter? | Rules, contracts or diff and consumers → risk plan or requested tests | Approved case implementation → qa-playwright-api-authoring |
| [bug-hunter](bug-hunter/SKILL.md) | Investigate a reported software bug | Symptom and reproduction → cause and verified fix when requested | Failed API run classification → qa-api-failure-triage |
| [prompt-engineering](prompt-engineering/SKILL.md) | Improve a prompt or template | Goal and examples → revised prompt and evaluation criteria | Skill instructions → writing-for-agents |
| [context-engineering](context-engineering/SKILL.md) | Which sources still apply? | Task and competing revisions → focused evidence and gaps | Durable onboarding → qa-project-context |
| [qa-api-failure-triage](qa-api-failure-triage/SKILL.md) | Why did this run fail? | Redacted trace, target and oracle → classification and next check | Known product reproduction → diagnosing-bugs |
| [qa-api-test-data](qa-api-test-data/SKILL.md) | How do we isolate records? | Ownership and lifecycle → factories and teardown | Audit only → qa-playwright-api-review |
| [qa-playwright-api-authoring](qa-playwright-api-authoring/SKILL.md) | Automate ready cases | Reviewed cases, rules and fixtures → mapped tests and run status | Unresolved cases → qa-zephyr-case-review |
| [qa-playwright-api-review](qa-playwright-api-review/SKILL.md) | Can this assertion miss a defect? | Spec, helpers and case evidence → located findings and corrections | Suite confidence → ai-qa-review |
| [qa-project-context](qa-project-context/SKILL.md) | Onboard this service | Config, fixtures and source revisions → verified project notes | One task with stale sources → context-engineering |
| [qa-zephyr-case-review](qa-zephyr-case-review/SKILL.md) | Are these cases testable? | Original export and rules → readiness, gaps and proposed corrections | Ready implementation → qa-playwright-api-authoring |

## Engineering (20)

- [choose-workflow](choose-workflow/SKILL.md) — Choose a microservice engineering workflow when the user asks which skill or next step fits.
- [to-spec](to-spec/SKILL.md) — Draft a testable microservice specification from agreed requirements or discussion; keep unresolved policy visible.
- [to-tickets](to-tickets/SKILL.md) — Split an agreed microservice specification or test plan into independently verifiable tasks with real blockers.
- [implement](implement/SKILL.md) — Implement a scoped product or tooling change from a microservice task; route API-only automation to the QA authoring skills.
- [implement-spec](implement-spec/SKILL.md) — Complete an authorized set of microservice tasks in dependency order while preserving existing work and reporting blocked tasks.
- [tdd](tdd/SKILL.md) — Implement or fix microservice application behavior test-first; use QA authoring skills for coverage of an existing API.
- [code-review](code-review/SKILL.md) — Review a product or tooling diff for requirement correctness and documented code standards; route detailed API automation reviews to QA review.
- [codebase-design](codebase-design/SKILL.md) — Design microservice module interfaces or test boundaries when observed coupling or testability problems justify a change.
- [diagnosing-bugs](diagnosing-bugs/SKILL.md) — Diagnose a microservice product bug or performance regression using a focused reproduction and falsifiable hypotheses; use QA triage for failed-run classification.
- [domain-modeling](domain-modeling/SKILL.md) — Clarify microservice domain terms, service ownership and important design decisions when terminology is ambiguous.
- [grill-with-docs](grill-with-docs/SKILL.md) — Clarify a microservice plan while recording agreed terminology and consequential decisions in existing project documents.
- [improve-codebase-architecture](improve-codebase-architecture/SKILL.md) — Investigate requested microservice architecture or testability friction and propose scoped behavior-preserving improvements.
- [pr](pr/SKILL.md) — Draft a concise microservice PR description from the actual diff, requirements and verification; publish only when requested.
- [prototype](prototype/SKILL.md) — Build a disposable microservice logic, API or event-flow experiment to answer a specific unresolved design question.
- [research](research/SKILL.md) — Research a microservice technology or contract question using primary sources and report cited facts, uncertainty and applicability.
- [retro](retro/SKILL.md) — Review a completed microservice QA or engineering session for evidenced workflow improvements without automatically adding tooling.
- [setup-workflow](setup-workflow/SKILL.md) — Adapt existing microservice project facts and workflow conventions for these skills when explicitly onboarding; no plugin or tracker setup is required.
- [wayfinder](wayfinder/SKILL.md) — Plan a large multi-session microservice effort as a small map of unresolved decisions and real dependencies; do not implement it automatically.
- [wizard](wizard/SKILL.md) — Prepare a safe human-run checklist or shell helper for manual microservice setup steps that the agent cannot complete.

- [triage](triage/SKILL.md) — Classify an incoming microservice request and prepare an evidence-backed local brief.

## Productivity (7)

- [grilling](grilling/SKILL.md) — Clarify material unresolved microservice design or workflow decisions in dependency order when the user asks to stress-test a plan.
- [grill-me](grill-me/SKILL.md) — Stress-test a microservice plan through a focused conversation without creating project documents by default.
- [handoff](handoff/SKILL.md) — Write a portable microservice QA or engineering handoff so a later session can continue from verified state.
- [teach](teach/SKILL.md) — Teach a focused microservice testing or engineering concept with a short practice task and feedback; record learning only when requested.
- [to-questionnaire](to-questionnaire/SKILL.md) — Draft an unsent questionnaire for a stakeholder who holds missing microservice requirements or operational knowledge.
- [wait-what](wait-what/SKILL.md) — Re-explain the preceding microservice or QA discussion in plain language when the user says it did not make sense.
- [writing-for-agents](writing-for-agents/SKILL.md) — Write or simplify microservice workflow instructions, skills or pointed-to documents with precise routing and minimal context loading.

## Linked workflows

Choose an entry point; these are optional paths rather than mandatory pipelines:

- Clarify and plan: grill-with-docs → to-spec → to-tickets.
- Build: implement or implement-spec → tdd for product changes, or the existing QA authoring skill for API tests → code-review or qa-playwright-api-review → pr when requested.
- Diagnose: qa-api-failure-triage for execution classification; diagnosing-bugs for an actual product reproduction and scoped fix.
- Research a large decision: wayfinder → research / prototype / grilling → to-spec when ready.
- Communicate: wait-what for explanation, to-questionnaire for missing stakeholder knowledge, handoff for transfer, teach for learning, retro for requested reflection.

Treat links as optional next tasks. Never recursively follow return links. The choose-workflow and setup-workflow entry points help select and onboard workflows; neither installs tooling. Existing Codex explicit-only policies are preserved in agents/openai.yaml where supplied. All local links require the referenced sibling skill to be copied when installing a partial set. No workflow requires the ignored archive or upstream clone.
