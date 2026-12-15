# Chapter 9: Architecture Patterns

How to shape a system: the main architecture styles, how to draw service boundaries, how services find each other and get their configuration, how they communicate, CQRS and event sourcing, sidecars and service meshes, how to migrate away from a legacy system, serverless, and serving many customers from one platform.

**Total time:** ~9 hours. **Prerequisites:** [Foundations](../Introduction/README.md) (especially Monolithic and Microservices Systems), [Networking](../Networking/README.md), [Messaging and Processing](../Messaging%20and%20Processing/README.md); [Reliability Patterns](../Reliability%20Patterns/README.md) is helpful for lessons 5 and 8.

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a house plan, an office reception desk, a thermostat, a restaurant kitchen, a bank passbook, renovating room by room), a diagram and the new words explained. Read that first, then the deeper sections.

![One application, three ways to split it](diagrams/monolith-vs-microservices.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Architecture Styles](1.%20Architecture%20Styles.md) | Compare layered, hexagonal and clean architecture; place monolith, modular monolith, SOA and microservices on one scale | 55 min |
| 2 | [Domain-Driven Design and Service Boundaries](2.%20Domain-Driven%20Design%20and%20Service%20Boundaries.md) | Find bounded contexts and aggregates; draw service boundaries that follow the business; apply Conway's law | 55 min |
| 3 | [Service Discovery](3.%20Service%20Discovery.md) | Explain registries and health-based membership; compare client-side and server-side discovery; use Kubernetes Services | 45 min |
| 4 | [Configuration Management and Feature Flags](4.%20Configuration%20Management%20and%20Feature%20Flags.md) | Keep config and secrets out of code; use dynamic config; release safely with flags and gradual rollouts | 45 min |
| 5 | [Communication Patterns](5.%20Communication%20Patterns.md) | Choose sync or async per interaction; use API composition, BFFs and anti-corruption layers | 50 min |
| 6 | [CQRS](6.%20CQRS.md) | Separate write and read models; build projections from events; handle eventual consistency | 45 min |
| 7 | [Event Sourcing](7.%20Event%20Sourcing.md) | Store events instead of state; use snapshots, optimistic concurrency and upcasting; know when it fits | 50 min |
| 8 | [Sidecar and Service Mesh](8.%20Sidecar%20and%20Service%20Mesh.md) | Explain sidecars, data and control planes; get mTLS, retries and telemetry from a mesh; weigh its cost | 50 min |
| 9 | [Migration Patterns](9.%20Migration%20Patterns.md) | Replace a legacy system with the strangler fig, branch by abstraction and parallel runs; move data safely | 50 min |
| 10 | [Serverless Architecture](10.%20Serverless%20Architecture.md) | Build event-driven systems from functions and managed services; handle cold starts, limits and cost | 45 min |
| 11 | [Multi-Tenancy](11.%20Multi-Tenancy.md) | Choose silo, pool or bridge; enforce tenant isolation; stop noisy neighbours | 45 min |

---

## Chapter checklist

- [ ] I can explain the dependency rule of hexagonal/clean architecture with ports and adapters
- [ ] I can argue for a modular monolith first, and name good reasons to extract a service
- [ ] I can explain bounded contexts and aggregates, and spot a bad service boundary
- [ ] I can describe how a call finds a healthy instance in Kubernetes
- [ ] I can explain the difference between deploying and releasing, and roll out a feature behind a flag
- [ ] I can label each interaction in a design as sync or async and justify it
- [ ] I can draw a CQRS pipeline and give users read-your-writes
- [ ] I can explain how event sourcing handles concurrency, snapshots and schema changes
- [ ] I can explain what a service mesh adds and when it isn't worth it
- [ ] I can plan a strangler-fig migration, including how the data moves
- [ ] I can say when serverless is a good fit and when containers are cheaper
- [ ] I can choose a tenancy model and explain how tenant data stays isolated

---

## Diagrams

| Diagram | Used in |
|---|---|
| [Monolith vs microservices](diagrams/monolith-vs-microservices.svg) · [Layered vs hexagonal](diagrams/layered-vs-hexagonal.svg) | Architecture Styles |
| [Bounded contexts](diagrams/bounded-contexts.svg) | Domain-Driven Design and Service Boundaries |
| [Service discovery](diagrams/service-discovery.svg) | Service Discovery |
| [Feature flag rollout](diagrams/feature-flag-rollout.svg) | Configuration Management and Feature Flags |
| [Backend for frontend](diagrams/bff-composition.svg) | Communication Patterns |
| [CQRS](diagrams/cqrs.svg) | CQRS |
| [Event sourcing](diagrams/event-sourcing.svg) | Event Sourcing |
| [Service mesh](diagrams/service-mesh.svg) | Sidecar and Service Mesh |
| [Strangler fig](diagrams/strangler-fig.svg) | Migration Patterns |
| [Serverless pipeline](diagrams/serverless-flow.svg) | Serverless Architecture |
| [Tenancy models](diagrams/tenancy-models.svg) | Multi-Tenancy |

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/architecture.py`](../tools/diagrams/architecture.py).

[← Chapter 8: Reliability Patterns](../Reliability%20Patterns/README.md) · [Back to the main guide](../README.md) · [Chapter 10: Observability →](../Observability/README.md)
