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

<<<<<<< HEAD
<table>
<tr>
<td width="33%" valign="top">
=======
| If you want to… | Go to |
|---|---|
| Learn system design from scratch | **[Chapter 1: Foundations](Introduction/README.md)**, then follow the chapters in order |
| Prepare for an interview in ~2 weeks | The [study plans](#study-plans) below |
| Revise one concept quickly | Read the **TL;DR** and **Test yourself** sections of that lesson |
| Practise full designs | [Case studies](#case-studies-hld) |
| Prepare for LLD / machine-coding rounds | [Low-Level Design](#low-level-design-lld) |
>>>>>>> f5f4d2a7efeae1dca98cd314a476e0e7d56d8451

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

<<<<<<< HEAD
Use it for every design question. Details: [how to approach a design problem](Introduction/1.%20What%20is%20System%20Design.md#6-how-to-approach-a-design-problem) · [back-of-the-envelope estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md)
=======
### 2. Networking ✅
*[Chapter overview & checklist →](Networking/README.md)*

| # | Lesson | Key ideas |
|---|---|---|
| 2.1 | [Networking Basics](Networking/1.%20Networking%20Basics.md) | Journey of a request, IPs, CIDR, NAT, VPC subnets |
| 2.2 | [OSI and TCP/IP Model](Networking/2.%20OSI%20and%20TCP-IP%20Model.md) | Layers, encapsulation, L4 vs L7 |
| 2.3 | [TCP vs UDP (and QUIC)](Networking/3.%20TCP%20vs%20UDP.md) | Handshakes, head-of-line blocking, when to use UDP |
| 2.4 | [HTTP and HTTPS](Networking/4.%20HTTP%20and%20HTTPS.md) | Status codes, HTTP/1.1 vs 2 vs 3, TLS 1.3, TLS termination |
| 2.5 | [Domain Name System (DNS)](Networking/5.%20Domain%20Name%20System.md) | Resolution, records, TTL, geo/latency routing |
| 2.6 | [Content Delivery Network (CDN)](Networking/6.%20Content%20Delivery%20Network.md) | Edge caching, Cache-Control, invalidation |
| 2.7 | [Forward Proxy vs Reverse Proxy](Networking/7.%20Forward%20and%20Reverse%20Proxy.md) | Egress proxies, reverse proxy duties, gotchas |
| 2.8 | [API Gateway](Networking/8.%20API%20Gateway.md) | Cross-cutting concerns, aggregation, BFF |
| 2.9 | [API Communication Styles](Networking/9.%20API%20Communication%20Styles.md) | REST vs gRPC vs GraphQL vs SOAP |
| 2.10 | [RESTful API Design](Networking/10.%20RESTful%20API%20Design.md) | Pagination, versioning, errors, async jobs |
| 2.11 | [Real-Time Communication](Networking/11.%20Real-Time%20Communication.md) | Polling, SSE, WebSockets, webhooks, scaling |
| 2.12 | [Virtualization vs Containerization](Networking/12.%20Virtualization%20vs%20Containerization.md) | VMs, containers, Kubernetes, serverless |

### 3. Load Balancing 📝

| # | Lesson |
|---|---|
| 3.1 | [Load Balancing Basics](Load%20Balancing/Load%20Balancing.md) |
| 3.2 | [Types of Load Balancing (L4 vs L7)](Load%20Balancing/Types%20of%20Load%20Balancing.md) |
| 3.3 | [Load Balancing Algorithms](Load%20Balancing/Load%20Balancing%20Algorithms.md) |
| 3.4 | [Load Balancer vs Reverse Proxy](Load%20Balancing/Load%20Balancer%20vs%20Reverse%20Proxy.md) |

### 4. Databases & Storage 📝

| # | Lesson |
|---|---|
| 4.1 | [Types of Databases](Databases/1.%20Database%20Types.md) |
| 4.2 | [Replication](Databases/2.%20Database%20Replication.md) |
| 4.3 | [Sharding](Databases/3.%20Database%20Sharding.md) |
| 4.4 | [Partitioning](Databases/4.%20Database%20Partitioning.md) |
| 4.5 | [Denormalization](Databases/5.%20Database%20Denormalization.md) |
| 4.6 | [Federation](Databases/6.%20Database%20Federation.md) |
| 4.7 | [Choosing the Right Database](Databases/7.%20Choosing%20the%20Right%20Database.md) |
| 4.8 | [Normalization](Databases/8.%20Database%20Normalization.md) |
| 🚧 | Indexing & query optimization · Transactions & isolation levels · Object storage (S3) |

### 5. Caching 📝

| # | Lesson |
|---|---|
| 5.1 | [Introduction to Caching](Caching/1.%20Introduction%20to%20Caching.md) |
| 5.2 | [Types of Caching](Caching/2.%20Types%20of%20Caching.md) |
| 5.3 | [Eviction Policies (LRU, LFU, FIFO)](Caching/3.%20Cache%20Eviction%20Policies.md) |
| 5.4 | [Write Strategies (through, back, around)](Caching/4.%20Cache%20Write%20Strategies.md) |
| 5.5 | [Cache Invalidation](Caching/5.%20Cache%20Invalidation.md) |

### 6. Messaging & Async Processing 📝

| # | Lesson |
|---|---|
| 6.1 | [Message Queues](Messaging%20and%20Processing/1.%20Message%20Queues.md) |
| 6.2 | [Publish–Subscribe](Messaging%20and%20Processing/2.%20Pub%20Sub%20Model.md) |
| 6.3 | [Event-Driven Architecture](Messaging%20and%20Processing/3.%20Event%20Driven%20Architecture.md) |
| 🚧 | Kafka deep dive · Delivery guarantees · Dead-letter queues & backpressure · Stream processing |

### 7. Distributed Systems 🚧
Consensus (Raft, Paxos) · Leader election · Quorums · Consistent hashing ([existing design](High%20Level%20Designs/Services/Design%20Consistent%20Hashing.md)) · Gossip protocols · Vector clocks & logical time · Distributed transactions (2PC, Saga)

### 8. Reliability & Resilience Patterns 🚧
Rate limiting · Circuit breaker · Bulkheads · Retries & backoff · Graceful degradation · Disaster recovery (RTO/RPO) · Chaos engineering

### 9. Architecture Patterns 🚧
CQRS · Event sourcing · Service discovery · Sidecar / service mesh · Serverless · BFF (Backend for Frontend)

### 10. Observability 🚧
Logs, metrics, traces · RED & USE methods · SLO-based alerting · Deployment strategies (blue-green, canary, rolling)

### 11. Security 🚧
AuthN vs AuthZ · OAuth 2.0 / OIDC / JWT · TLS & encryption at rest · API security · DDoS & WAF
>>>>>>> f5f4d2a7efeae1dca98cd314a476e0e7d56d8451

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