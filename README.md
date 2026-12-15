# System Design Principles

<div align="center">

<img src="assets/banner.svg" alt="System Design Principles: from first principles to real-world architectures" width="100%">

<br/>

![Chapters](https://img.shields.io/badge/chapters-12-4F46E5?style=flat-square)
![Lessons](https://img.shields.io/badge/lessons-50%2B-0EA5E9?style=flat-square)
![Diagrams](https://img.shields.io/badge/diagrams-draw.io%20%2B%20mermaid-10B981?style=flat-square)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-F59E0B?style=flat-square)

**[Start here](Introduction/README.md)** &nbsp;·&nbsp;
**[Roadmap](#roadmap)** &nbsp;·&nbsp;
**[Chapters](#chapters)** &nbsp;·&nbsp;
**[Case studies](High%20Level%20Designs/README.md)** &nbsp;·&nbsp;
**[LLD](SOLID%20Principles/SOLID%20Principles%20in%20Java.md)** &nbsp;·&nbsp;
**[Study plans](#study-plans)**

</div>

---

A structured, end-to-end guide to **system design**, written to be read like a textbook and revised like a cheat sheet. Each lesson covers **why** a concept exists, **how** it works (with diagrams), its **trade-offs**, how it comes up **in interviews**, and ends with **self-test questions**.

<table>
<tr>
<td width="33%" valign="top">

### 🧭 New to system design?
Start with **[Chapter 1: Foundations](Introduction/README.md)** and follow the chapters in order. Each one builds on the last.

</td>
<td width="33%" valign="top">

### ⏱️ Interview in 2 weeks?
Follow the **[study plan](#study-plans)**: core concepts in week 1, a timed case study every day in week 2.

</td>
<td width="33%" valign="top">

### 🔁 Revising?
Every lesson opens with a **TL;DR** and ends with **Test yourself** questions with hidden answers.

</td>
</tr>
</table>

---

## Roadmap

<img src="assets/roadmap.svg" alt="Learning path: 12 chapters from Foundations to Case Studies" width="100%">

The full topic-by-topic roadmap, with book chapters to read alongside, is in **[System Design Principles Roadmap (PDF)](System%20Design%20Principles%20Roadmap.pdf)**.

## The interview framework

<img src="assets/framework.svg" alt="Six-step framework: clarify, estimate, define, draw, deep-dive, wrap up" width="100%">

---

## Chapters

| No | Chapter | What you'll learn | Status |
|:-:|---|---|:-:|
| 1 | **[Foundations](Introduction/README.md)** | How web apps work, scalability, availability, reliability, consistency, CAP/PACELC, latency, idempotency, estimation | ✅ |
| 2 | **[Networking](Networking/README.md)** | IP and NAT, TCP/UDP, HTTP and TLS, DNS, CDN, proxies, API gateway, REST/gRPC/GraphQL, real-time | ✅ |
| 3 | **[Load Balancing](Load%20Balancing/README.md)** | L4 vs L7, algorithms, health checks and failover, sticky sessions, global load balancing, auto scaling | ✅ |
| 4 | **[Databases](Databases/README.md)** | SQL vs NoSQL, transactions, indexing, normalization, replication, partitioning, sharding, storage types, search and geospatial indexes | ✅ |
| 5 | **[Caching](Caching/README.md)** | Cache layers, read/write strategies, eviction, invalidation, common problems, Redis | ✅ |
| 6 | **[Messaging](Messaging%20and%20Processing/README.md)** | Queues, pub/sub, delivery guarantees, Kafka, event-driven design, outbox, sagas, stream processing | ✅ |
| 7 | **[Distributed Systems](Distributed%20Systems/README.md)** | Partial failure, clocks, failure detection, leader election, Raft, quorums, CRDTs, 2PC, distributed locks, unique IDs, consistent hashing, Bloom filters | ✅ |
| 8 | **[Reliability Patterns](Reliability%20Patterns/README.md)** | Timeouts and retries, circuit breakers, bulkheads, rate limiting, load shedding, failover, disaster recovery, chaos engineering | ✅ |
| 9 | **[Architecture Patterns](Architecture%20Patterns/README.md)** | Architecture styles, DDD and service boundaries, service discovery, config and feature flags, CQRS, event sourcing, service mesh, migrations, serverless, multi-tenancy | ✅ |
| 10 | **[Observability](Observability/README.md)** | Logs, metrics, traces, SLOs and burn-rate alerting, incident management, deployment strategies, CI/CD | ✅ |
| 11 | **[Security](Security/README.md)** | Threat modelling, AuthN/AuthZ, JWT, OAuth 2.0 and OIDC, access control, encryption and KMS, secrets and passwords, API security, OWASP Top 10, network security, compliance | ✅ |
| 12 | **[Case Studies](High%20Level%20Designs/README.md)** | End-to-end designs from URL shortener to YouTube | 📝 |

All case studies will follow the same template: **requirements → estimation → API → data model → high-level design → deep dives → bottlenecks → trade-offs**.

---

## How each lesson is built

| Section | Why it's there |
|---|---|
| **TL;DR** | The one paragraph to remember |
| **Why it matters** | The problem the concept solves |
| **How it works** | Explanation with diagrams: Mermaid for flows, draw.io for architecture |
| **Trade-offs** | Comparison tables: when to use it and when not to |
| **Real-world examples** | Named technologies and companies |
| **Interview angle** | How it comes up and what a strong answer sounds like |
| **Test yourself** | Questions with collapsible answers |

---

## Repository layout

```
.
├── README.md
├── System Design Principles Roadmap.pdf
├── Introduction/            ← chapter 1 (each chapter has a README.md index)
│   └── diagrams/            ← *.svg (shown on GitHub) + *.drawio (editable source)
├── Networking/ · Load Balancing/ · Databases/ · Caching/ · Messaging and Processing/
├── Distributed Systems/ · Reliability Patterns/ · Architecture Patterns/ · Observability/ · Security/
├── High Level Designs/      ← case studies
├── SOLID Principles/        ← low-level design
├── assets/                  ← README graphics
└── tools/                   ← scripts that generate the graphics
```

Diagrams: open any `.drawio` file at [app.diagrams.net](https://app.diagrams.net) or with the VS Code *Draw.io Integration* extension. After editing, export it to SVG with the same name.

---

## Study plans

### Full course (8 weeks, 1 hour/day)

| Week | Focus |
|---|---|
| 1 | [Foundations](Introduction/README.md): do every "Test yourself" |
| 2 | Networking + Load Balancing |
| 3 | Databases |
| 4 | Caching + Messaging |
| 5 | Distributed systems + Reliability patterns |
| 6 | Architecture patterns, observability, security |
| 7–8 | Case studies: one per day, timed at 45 min, then compare with the written solution |

---

## Further reading

These are excellent resources to go deeper. This guide is written in its own words and with its own diagrams.

- **Designing Data-Intensive Applications**, Martin Kleppmann
- **System Design Interview**, Vols. 1 & 2, Alex Xu
- [The System Design Primer](https://github.com/donnemartin/system-design-primer)
- [roadmap.sh: System Design](https://roadmap.sh/system-design)
- [Gaurav Sen on YouTube](https://www.youtube.com/@GauravSen)
- [GeeksforGeeks: System Design Tutorial](https://www.geeksforgeeks.org/system-design-tutorial/)
- [takeUforward: System Design roadmap](https://takeuforward.org/system-design/complete-system-design-roadmap-with-videos-for-sdes)
- **AWS** [Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)

---

## Contributing

Corrections and new topics are welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the lesson template, the diagram workflow and the commit conventions.

---