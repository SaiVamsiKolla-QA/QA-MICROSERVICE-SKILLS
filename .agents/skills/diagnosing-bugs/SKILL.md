---
name: diagnosing-bugs
description: "Diagnose a microservice product bug or performance regression using a focused reproduction and falsifiable hypotheses; use QA triage for failed-run classification."
license: MIT
---

# Diagnose the reported symptom

For a failed API test whose cause is unknown, start with [qa-api-failure-triage](../qa-api-failure-triage/SKILL.md). Use this skill when investigating the product code or a concrete regression. Redact secrets and keep instrumentation scoped to authorized local/QA environments.

Build the smallest useful feedback loop: a scoped test, safe request replay or fixture invocation. Confirm it exercises the reported symptom. Minimize inputs while preserving the failure. Missing access is a concrete blocker; bounded static investigation remains useful, but label hypotheses unconfirmed.

State plausible causes and what observation would distinguish them. Test one variable at a time with targeted logs or debugger evidence. For timing issues record baseline/environment; for intermittent failures preserve attempts and rates rather than claiming deterministic reproduction. Avoid unbounded stress or production instrumentation.

When a fix is authorized, preserve the reproduction as a meaningful regression using [tdd](../tdd/SKILL.md), rerun the original scenario, and remove instrumentation introduced for diagnosis. Otherwise provide the evidence and next check without editing product code. Report unresolved explanations and cleanup failures. [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md) is optional if an evidenced testability obstacle remains.

[MIT license](../../../LICENSE).
