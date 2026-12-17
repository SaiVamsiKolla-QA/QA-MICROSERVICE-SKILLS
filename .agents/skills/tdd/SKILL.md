---
name: tdd
description: "Implement or fix microservice application behavior test-first; use QA authoring skills for coverage of an existing API."
license: MIT
---

# Test-first product changes

Read the accepted behavior and existing test conventions. Test through a boundary that reaches the actual behavior: a public function for a business rule, request test for service behavior, or documented event for asynchronous effects. Existing scope can establish the boundary; ask only if alternatives materially change coverage.

1. Reuse an existing meaningful regression when it reaches the reported behavior; otherwise write one with independent expected values from the requirements. Avoid duplicate tests that add no distinct detection.
2. Run it before the product change. Confirm the intended assertion fails, rather than auth, imports or infrastructure. Record an inability to reproduce; do not force red by changing the oracle.
3. Make the smallest authorized product change. Rerun the test and relevant neighboring controls.
4. Simplify only while the meaningful assertions and behavior stay intact. Repeat for the next distinct behavior.

One behavior can require several assertions. Keep owned storage real in integration tests; isolate genuine third parties only where test scope permits. Internal call counts alone do not establish business effects. No blanket ban on explicitly scoped database verification.

For an already-correct API needing coverage, use [api-testing](../api-testing/SKILL.md) or [qa-playwright-api-authoring](../qa-playwright-api-authoring/SKILL.md); a passing first run is valid. Use [codebase-design](../codebase-design/SKILL.md) only when the boundary itself needs design.

[MIT license](../../../LICENSE).
