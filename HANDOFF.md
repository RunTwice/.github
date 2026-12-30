# Six-Field Evidence Handoff Contract

RunTwice splits testing into two complementary perspectives backed by independent deterministic tools:

- **White-box verification (`runtwice`)** — pre-merge / module-level risk discovery, invariants, stateful sequences, targeted mutations, and deterministic checks. Minimal regression tests, seeds, and specs land **in the target repository**.
- **User-journey QA (`experimental/user-journey-testing`)** — real end-to-end user journeys, multi-SDK/version compatibility, sustained load/resource envelopes, and fault recovery from public surfaces. QA assets live **independently** of internal unit tests.

To exchange clues cleanly in either direction without coupling tools or dumping raw logs, pass a single 6-field record:

| Field | What to write |
| --- | --- |
| `subject` | Component, service, version/commit, and public entry point being exercised. |
| `claim` | The user-visible contract, promise, or journey expectation under check. |
| `conditions` | Deployment mode, relevant defaults/flags, SDK/client version, concurrency, load, or injected fault. |
| `reproducer` | Exact public command, script path, seed, or minimal steps to replay the run. |
| `oracle` | Independent expected outcome (contract rule, conservation law, or user-visible state). |
| `evidence` | Status (`confirmed`, `no_violation_observed`, `blocked`, or `inconclusive`), key observation/assertion, metrics, and elapsed time. |

## Example

```yaml
subject: "routing-service@example (POST /v1/dispatch)"
claim: "After a failed binding update rolls back, subsequent requests use and bill the last committed provider."
conditions: "Default SQLite deployment; binding update fails validation after write."
reproducer: "python3 -m tests.repro_rollback_dispatch --seed 42"
oracle: "Outgoing dispatch provider and usage record match get_committed_binding(tenant)."
evidence: "confirmed — committed=provider-a, dispatched=provider-b, elapsed=0.08s"
```

## Working norms

- Thoroughly testing a high-risk path and reporting `no_violation_observed` with verifiable scope carries the same value as reporting a `confirmed` defect.
- Zero relevant observations, unhit triggers, skipped checks, or incomplete harness runs are reported as `inconclusive`.
- Group findings that share the same root cause into one handoff record.
