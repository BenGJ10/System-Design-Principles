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

## 📍 Roadmap

<img src="assets/roadmap.svg" alt="Learning path: 12 chapters from Foundations to Case Studies" width="100%">

## 🧩 The interview framework

<img src="assets/framework.svg" alt="Six-step framework: clarify, estimate, define, draw, deep-dive, wrap up" width="100%">

Use it for every design question. Details: [how to approach a design problem](Introduction/1.%20What%20is%20System%20Design.md#6-how-to-approach-a-design-problem) · [back-of-the-envelope estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md)

---

## 📚 Chapters

| # | Chapter | What you'll learn | Status |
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

<sub>✅ revamped (full lesson format) &nbsp;·&nbsp; 📝 notes available, revamp in progress &nbsp;·&nbsp; 🚧 planned</sub>

<details>
<summary><b>1 · Foundations</b>: 11 lessons</summary>
<br/>

| # | Lesson | Key ideas |
|:-:|---|---|
| 1.1 | [What is System Design?](Introduction/1.%20What%20is%20System%20Design.md) | HLD vs LLD, requirements, building blocks |
| 1.2 | [Monolith vs Microservices](Introduction/2.%20Monolithic%20and%20Microservices%20Systems.md) | Modular monolith, strangler fig, distributed-systems fallacies |
| 1.3 | [Scalability](Introduction/3.%20Scalability.md) | Scale up vs out, tier-by-tier playbook |
| 1.4 | [Availability](Introduction/4.%20Availability.md) | Nines, series/parallel maths, SLOs, multi-AZ |
| 1.5 | [Reliability](Introduction/5.%20Reliability.md) | SPOFs, retries with jitter, circuit breakers |
| 1.6 | [Consistency Models](Introduction/6.%20Consistency.md) | Strong → eventual, `R + W > N` |
| 1.7 | [CAP & PACELC](Introduction/7.%20CAP%20Theorem.md) | CP vs AP, why "CA" is a trap |
| 1.8 | [Concurrency & Parallelism](Introduction/8.%20Concurrency%20and%20Parallelism.md) | Race conditions, locking, Amdahl's law |
| 1.9 | [Latency vs Throughput](Introduction/9.%20Latency%20vs%20Throughput.md) | Percentiles, Little's Law, latency numbers |
| 1.10 | [Idempotency & Statelessness](Introduction/10.%20Idempotency%20and%20Statelessness.md) | Idempotency keys, sessions, JWT |
| 1.11 | [Back-of-the-Envelope Estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md) | QPS, storage, bandwidth, worked example |

</details>

<details>
<summary><b>2 · Networking</b>: 9 lessons</summary>
<br/>

[Networking Basics](Networking/1.%20Networking%20Basics.md) ·
[TCP/IP Model](Networking/2.%20TCP-IP%20Model.md) ·
[DNS](Networking/3.%20Domain%20Name%20System.md) ·
[CDN](Networking/4.%20Content%20Delivery%20Network.md) ·
[API Communication](Networking/5.%20API%20Communication.md) ·
[Forward vs Reverse Proxy](Networking/6.%20Proxy%20and%20Reverse%20Proxy.md) ·
[API Gateway](Networking/7.%20API%20Gateway.md) ·
[RESTful APIs](Networking/8.%20RESTful%20APIs.md) ·
[Virtualization vs Containerization](Networking/9.%20Virtualization%20vs%20Containerization.md)

</details>

<details>
<summary><b>3 · Load Balancing</b>: 4 lessons</summary>
<br/>

[Load Balancing Basics](Load%20Balancing/Load%20Balancing.md) ·
[Types (L4 vs L7)](Load%20Balancing/Types%20of%20Load%20Balancing.md) ·
[Algorithms](Load%20Balancing/Load%20Balancing%20Algorithms.md) ·
[Load Balancer vs Reverse Proxy](Load%20Balancing/Load%20Balancer%20vs%20Reverse%20Proxy.md)

</details>

<details>
<summary><b>4 · Databases</b>: 8 lessons</summary>
<br/>

[Database Types](Databases/1.%20Database%20Types.md) ·
[Replication](Databases/2.%20Database%20Replication.md) ·
[Sharding](Databases/3.%20Database%20Sharding.md) ·
[Partitioning](Databases/4.%20Database%20Partitioning.md) ·
[Denormalization](Databases/5.%20Database%20Denormalization.md) ·
[Federation](Databases/6.%20Database%20Federation.md) ·
[Choosing the Right Database](Databases/7.%20Choosing%20the%20Right%20Database.md) ·
[Normalization](Databases/8.%20Database%20Normalization.md)

</details>

<details>
<summary><b>5 · Caching</b>: 5 lessons</summary>
<br/>

[Introduction to Caching](Caching/1.%20Introduction%20to%20Caching.md) ·
[Types of Caching](Caching/2.%20Types%20of%20Caching.md) ·
[Eviction Policies](Caching/3.%20Cache%20Eviction%20Policies.md) ·
[Write Strategies](Caching/4.%20Cache%20Write%20Strategies.md) ·
[Cache Invalidation](Caching/5.%20Cache%20Invalidation.md)

</details>

<details>
<summary><b>6 · Messaging</b>: 3 lessons</summary>
<br/>

[Message Queues](Messaging%20and%20Processing/1.%20Message%20Queues.md) ·
[Publish–Subscribe](Messaging%20and%20Processing/2.%20Pub%20Sub%20Model.md) ·
[Event-Driven Architecture](Messaging%20and%20Processing/3.%20Event%20Driven%20Architecture.md)

</details>

---

## 💼 Case studies

Every design follows the same path: **requirements → estimation → API → data model → architecture → deep dives → trade-offs**.

| Design | Level | Core concepts | Status |
|---|:-:|---|:-:|
| [A Real-World System Architecture](High%20Level%20Designs/Services/A%20Real%20World%20System%20Architecture.md) | 🟢 | How the building blocks fit together | 📝 |
| [URL Shortener](High%20Level%20Designs/Services/Design%20a%20URL%20Shortener.md) | 🟢 | ID encoding, caching, read-heavy scaling | 📝 |
| [Unique ID Generator](High%20Level%20Designs/Services/Design%20a%20Unique%20ID%20Generator.md) | 🟢 | Snowflake IDs, clock issues | 📝 |
| [OTP Service](High%20Level%20Designs/Services/Design%20a%20OTP%20Service.md) | 🟢 | Expiry, rate limiting, security | 📝 |
| [Sign-up System](High%20Level%20Designs/Services/Design%20a%20SignUp%20System.md) | 🟢 | Validation, uniqueness, async email | 📝 |
| [Consistent Hashing](High%20Level%20Designs/Services/Design%20Consistent%20Hashing.md) | 🟡 | Hash rings, virtual nodes, rebalancing | 📝 |
| Rate Limiter · Notification System · Distributed Cache | 🟡 | | 🚧 |
| Chat App · News Feed · Search Autocomplete | 🟡 | | 🚧 |
| Video Streaming · Ride Sharing · Cloud Storage · Payments | 🔴 | | 🚧 |

<sub>🟢 beginner &nbsp;·&nbsp; 🟡 intermediate &nbsp;·&nbsp; 🔴 advanced</sub>

---

## 🧱 Low-level design

| Topic | Status |
|---|:-:|
| [LLD Roadmap](LLD_Roadmap.md): OOP → SOLID → design patterns → practice problems | 📝 |
| [SOLID Principles (Java)](SOLID%20Principles/SOLID%20Principles%20in%20Java.md) | 📝 |
| OOP fundamentals · Design patterns · UML · Parking lot, Elevator, BookMyShow… | 🚧 |

---

## 📅 Study plans

<details>
<summary><b>Full course</b>: ~8 weeks at 1 hour/day</summary>
<br/>

| Week | Focus |
|:-:|---|
| 1 | [Foundations](Introduction/README.md): answer every *Test yourself* before peeking |
| 2 | Networking + Load Balancing |
| 3 | Databases |
| 4 | Caching + Messaging |
| 5 | Distributed systems + reliability patterns |
| 6 | Architecture patterns, observability, security |
| 7–8 | One case study a day: 45 minutes on your own, then compare with the write-up |

</details>

<details>
<summary><b>Fast track</b>: 2 weeks before an interview</summary>
<br/>

| Days | Focus |
|:-:|---|
| 1–3 | Foundations: lessons 1, 3, 4, 6, 7, 10, 11 |
| 4–6 | Load balancing, caching, databases (types, replication, sharding, choosing) |
| 7 | Message queues + pub/sub |
| 8–14 | One timed case study a day using the [framework](#-the-interview-framework) |

</details>

---

## 📖 How each lesson is built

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

## 🔗 Further reading

**Books:** *Designing Data-Intensive Applications* (Kleppmann) · *System Design Interview* Vol. 1 & 2 (Alex Xu)
**Online:** [System Design Primer](https://github.com/donnemartin/system-design-primer) · [roadmap.sh](https://roadmap.sh/system-design) · [AWS Well-Architected](https://aws.amazon.com/architecture/well-architected/) · [Gaurav Sen](https://www.youtube.com/@GauravSen) · [takeUforward](https://takeuforward.org/system-design/complete-system-design-roadmap-with-videos-for-sdes) · [GeeksforGeeks](https://www.geeksforgeeks.org/system-design-tutorial/)

The lessons here are written in their own words, with original diagrams.

## 🤝 Contributing

Corrections and new topics are welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the lesson template, the diagram workflow and the commit conventions.

<div align="center"><sub>If this guide helps you, consider giving it a ⭐</sub></div>
