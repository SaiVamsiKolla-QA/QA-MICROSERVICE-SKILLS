# Build API tests in executable slices

Use this approach when adding coverage or implementing approved cases. The scope is the behavior callers can observe through the agreed service boundary, not the service's private implementation. Existing requirements and the requested scope can establish that boundary; a separate approval round is unnecessary.

## Pick the boundary and its limits

Identify the request operation and the independent observation that proves the result: for example, POST followed by owner GET, a denied DELETE followed by unchanged owner state, or an event on a documented topic. State what this boundary cannot establish. An HTTP test does not prove downstream delivery unless that effect is observed. Use the contract's consistency window for asynchronous effects with bounded polling, not a guessed sleep.

Keep the service and its owned persistence real for integration coverage. Stub an external dependency only when the agreed test scope permits it; such a run does not establish the real downstream integration. Internal call counts are not a substitute for an observable business outcome. Database reads can be useful for diagnosis or explicitly scoped persistence checks; do not make tests depend on private storage layout merely for convenience.

## One complete behavior before the next

1. Choose one documented behavior and independent expected values. Reuse the existing request fixture, auth and cleanup. Include enough status, schema, business-value and state assertions to prove that behavior; one behavior may need several assertions.
2. Implement and execute that complete test before expanding to more scenarios. This exposes setup and contract misunderstandings early. Keep failed and blocked behavior visible while continuing independent coverage.
3. If reproducing a known defect, first confirm failure at the intended business assertion. A missing token, unreachable server or broken fixture is not that reproduction. If existing service behavior is correct, an initially passing test is valid; do not falsify expectations or require a product change just to manufacture red.
4. When a product fix is within scope, rerun the same regression after the fix. Otherwise report the evidenced defect and leave the unresolved failure visible. Simplify test code after the scenario works while preserving its independent oracle and every cleanup attempt.

For the synthetic Orders example, a slice is creating quantity 2 at 125 cents, asserting the contract's independent 250-cent result, then reading back the owned order. Next add a distinct permission or boundary scenario. The fixture must own cleanup from before the create request, even if that first assertion fails. Do not copy these example values into work-service tests.

Adapted TDD guidance for microservice API testing. [MIT license](../../../../LICENSE).
