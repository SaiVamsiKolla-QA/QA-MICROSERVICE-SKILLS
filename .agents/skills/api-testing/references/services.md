# Verify a service boundary

## Contract drift

Resolve references and compare operations by version, direction and schema dialect. Check security, parameters, media types, status, headers, required fields, nullability, constraints and additional properties. A new required request field can break old callers. Removing a response guarantee or widening an enum can break readers even when new payloads validate. Check actual consumers including strict decoders before declaring compatibility.

Trace a renamed field through transformations to a consumer assertion. Exercise old clients against the candidate provider and reverse combinations supported during rollout. Record affected versions, unknown consumers and migration or rollback checks. Schema validation alone establishes shape. For existing Pact workflows exercise the real consumer client against defined interactions, then verify the resulting versioned contract against the provider with isolated provider states. Report pending or missing provider results separately from integration evidence.

## Delayed effects

Map producer → event or webhook → consumer → observable state. Identify the owner, correlation key, transformation and invariant at each checkpoint. Distinguish acceptance from completion. Observe delivery and independent persisted effects for the same operation.

Submit once. Poll an authorized read using the remaining agreed deadline to bound each request and wait. Respect documented backoff. Retry only transient states, stop on terminal failure or unexpected responses and verify final values on success. Report elapsed time, last safe observation and missing checkpoint. A local test timeout without a service budget proves only incomplete observation.

Where supported, exercise delayed, duplicate and out-of-order deliveries, partial writes and recovery in isolation. Verify deduplication, ordering or compensation per contract. One early empty read cannot establish lasting absence. Use a documented observation window or terminal signal.

## Reliability

Define workload mix, concurrency, data volume, warmup, sample count and measurement window. Separate request latency from completion duration. Report p50/p95/p99 with units, errors, timeouts, payload size, availability denominator and resource trends where measurable. Compare equivalent runs, including sustained load and recovery when authorized. Flag sparse tails. Use only agreed thresholds. Require explicit authorization for disruptive shared or production tests, with stop criteria and recovery ownership.
