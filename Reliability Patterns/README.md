# Chapter 8: Reliability Patterns

The patterns that keep a system working when parts of it fail or get overloaded: timeouts and retries, circuit breakers, bulkheads, rate limiting, load shedding and graceful degradation, redundancy and failover, disaster recovery, and chaos engineering to prove it all works.

**Total time:** ~6–7 hours. **Prerequisites:** [Foundations](../Introduction/README.md) (especially Availability and Reliability), [Load Balancing](../Load%20Balancing/README.md); [Distributed Systems](../Distributed%20Systems/README.md) is helpful for lessons 6 and 7.

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a fuse box, a ship's watertight walls, a restaurant booking, a spare tyre, a fire drill), a diagram and the new words explained. Read that first, then the deeper sections.

![A circuit breaker over time](diagrams/breaker-timeline.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Timeouts and Retries](1.%20Timeouts%20and%20Retries.md) | Set timeouts; retry only safe operations with backoff and jitter; avoid retry storms; propagate deadlines | 55 min |
| 2 | [Circuit Breakers](2.%20Circuit%20Breakers.md) | Explain closed, open and half-open; configure thresholds; choose fallbacks | 45 min |
| 3 | [Bulkheads and Isolation](3.%20Bulkheads%20and%20Isolation.md) | Isolate dependencies, tenants and priorities; explain cells and shuffle sharding | 45 min |
| 4 | [Rate Limiting](4.%20Rate%20Limiting.md) | Compare token bucket, leaky bucket and window algorithms; build a distributed limiter with Redis | 60 min |
| 5 | [Load Shedding and Graceful Degradation](5.%20Load%20Shedding%20and%20Graceful%20Degradation.md) | Explain goodput collapse; shed by priority; degrade optional features with flags | 50 min |
| 6 | [Redundancy and Failover](6.%20Redundancy%20and%20Failover.md) | Choose active-active or active-passive; size N+1 across zones; fail over stateful systems safely | 50 min |
| 7 | [Disaster Recovery](7.%20Disaster%20Recovery.md) | Set RPO and RTO; pick a DR strategy; design immutable, tested backups | 50 min |
| 8 | [Chaos Engineering](8.%20Chaos%20Engineering.md) | Design a safe chaos experiment; run game days; pick tools | 40 min |

---

## Chapter checklist

- [ ] I can choose a timeout from a dependency's latency and explain why every network call needs one
- [ ] I can explain why retries need backoff, jitter, limits and idempotency
- [ ] I can draw the circuit breaker state machine and name a fallback for a given dependency
- [ ] I can explain how one slow dependency can take down a service, and how bulkheads prevent it
- [ ] I can implement a token bucket and explain the fixed-window boundary problem
- [ ] I can explain goodput collapse and how load shedding prevents it
- [ ] I can list which parts of a page are core and how the rest degrades
- [ ] I can size capacity so losing one zone doesn't overload the others
- [ ] I can explain RPO and RTO and choose between backup-and-restore, pilot light, warm standby and active-active
- [ ] I can explain why replicas aren't backups
- [ ] I can design a chaos experiment with a steady state, hypothesis and abort condition

---

## Diagrams

| Diagram | Used in |
|---|---|
| [Retry storm vs jitter](diagrams/retry-storm-vs-jitter.svg) · [Deadline budget](diagrams/deadline-budget.svg) | Timeouts and Retries |
| [Circuit breaker timeline](diagrams/breaker-timeline.svg) | Circuit Breakers |
| [Shared vs separate pools](diagrams/shared-vs-separate-pools.svg) · [Cell-based architecture](diagrams/cell-architecture.svg) | Bulkheads and Isolation |
| [Token bucket](diagrams/token-bucket.svg) · [Fixed-window burst](diagrams/fixed-window-burst.svg) · [Shared rate limiter](diagrams/shared-rate-limiter.svg) | Rate Limiting |
| [Goodput collapse](diagrams/goodput-collapse.svg) · [Graceful degradation](diagrams/graceful-degradation.svg) | Load Shedding and Graceful Degradation |
| [Active-passive vs active-active](diagrams/active-passive-vs-active.svg) · [Failure domains](diagrams/failure-domains.svg) | Redundancy and Failover |
| [RPO and RTO](diagrams/rpo-rto-timeline.svg) · [DR strategies](diagrams/dr-strategies.svg) | Disaster Recovery |
| [Chaos experiment loop](diagrams/chaos-loop.svg) | Chaos Engineering |

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/reliability.py`](../tools/diagrams/reliability.py).

[← Chapter 7: Distributed Systems](../Distributed%20Systems/README.md) · [Back to the main guide](../README.md) · [Chapter 9: Architecture Patterns →](../Architecture%20Patterns/README.md)
