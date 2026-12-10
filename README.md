# System Design Principles


<div align="center">

<img src="assets/banner.svg" alt="System Design Principles: from first principles to real-world architectures" width="100%">

<br/>

![Chapters](https://img.shields.io/badge/chapters-12-4F46E5?style=flat-square)
![Lessons](https://img.shields.io/badge/lessons-50%2B-0EA5E9?style=flat-square)
![Diagrams](https://img.shields.io/badge/diagrams-draw.io%20%2B%20mermaid-10B981?style=flat-square)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-F59E0B?style=flat-square)

**[Start here](Introduction/README.md)** &nbsp;·&nbsp;
**[Roadmap](#-roadmap)** &nbsp;·&nbsp;
**[Chapters](#-chapters)** &nbsp;·&nbsp;
**[Case studies](#-case-studies)** &nbsp;·&nbsp;
**[LLD](#-low-level-design)** &nbsp;·&nbsp;
**[Study plans](#-study-plans)**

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
Follow the **[fast track](#-study-plans)**: core concepts in week 1, a timed case study every day in week 2.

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

## The interview framework

<img src="assets/framework.svg" alt="Six-step framework: clarify, estimate, define, draw, deep-dive, wrap up" width="100%">

Use it for every design question. Details: [how to approach a design problem](Introduction/1.%20What%20is%20System%20Design.md#6-how-to-approach-a-design-problem) · [back-of-the-envelope estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md)

---

## Chapters

| No | Chapter | What you'll learn | Status |
|:-:|---|---|:-:|
| 1 | **[Foundations](Introduction/README.md)** | Scalability, availability, reliability, consistency, CAP/PACELC, latency, idempotency, estimation | ✅ |
| 2 | **[Networking](Networking/1.%20Networking%20Basics.md)** | TCP/IP, DNS, CDN, REST/gRPC/GraphQL/WebSockets, proxies, API gateway | 📝 |
| 3 | **[Load Balancing](Load%20Balancing/Load%20Balancing.md)** | L4 vs L7, algorithms, health checks, LB vs reverse proxy | 📝 |
| 4 | **[Databases](Databases/1.%20Database%20Types.md)** | SQL vs NoSQL, replication, sharding, partitioning, (de)normalization | 📝 |
| 5 | **[Caching](Caching/1.%20Introduction%20to%20Caching.md)** | Cache types, eviction, write strategies, invalidation | 📝 |
| 6 | **[Messaging](Messaging%20and%20Processing/1.%20Message%20Queues.md)** | Message queues, pub/sub, event-driven architecture | 📝 |
| 7 | Distributed Systems | Consensus (Raft), leader election, quorums, clocks, 2PC and sagas | 🚧 |
| 8 | Reliability Patterns | Rate limiting, circuit breakers, bulkheads, disaster recovery | 🚧 |
| 9 | Architecture Patterns | CQRS, event sourcing, service discovery, sidecar, serverless | 🚧 |
| 10 | Observability | Logs, metrics, traces, SLO alerting, deployment strategies | 🚧 |
| 11 | Security | AuthN/AuthZ, OAuth 2.0, JWT, TLS, API security | 🚧 |
| 12 | **[Case Studies](#-case-studies)** | End-to-end designs from URL shortener to YouTube | 📝 |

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

<details>
<summary><b>Repository layout</b></summary>
<br/>

```
.
├── README.md
├── HLD_Roadmap.md · LLD_Roadmap.md
├── Introduction/            ← chapter 1 (each chapter has a README.md index)
│   └── diagrams/            ← *.svg (shown on GitHub) + *.drawio (editable source)
├── Networking/ · Load Balancing/ · Databases/ · Caching/ · Messaging and Processing/
├── High Level Designs/      ← case studies
├── SOLID Principles/        ← low-level design
├── assets/                  ← README graphics
└── tools/                   ← scripts that generate the graphics
```

Diagrams: open any `.drawio` file at [app.diagrams.net](https://app.diagrams.net) or with the VS Code *Draw.io Integration* extension. After editing, export it to SVG with the same name.

</details>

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