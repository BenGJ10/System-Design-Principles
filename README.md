# System Design Principles

A structured, end-to-end guide to **system design** (High-Level and Low-Level Design), written as a textbook you can study in order and a reference you can come back to before interviews.

Each lesson explains **why** something exists, **how** it works (with diagrams), the **trade-offs**, how it shows up **in interviews**, and ends with **self-test questions**.

---

## Start here

| If you want to… | Go to |
|---|---|
| Learn system design from scratch | **[Chapter 1: Foundations](Introduction/README.md)**, then follow the chapters in order |
| Prepare for an interview in ~2 weeks | The [fast track](#fast-track-2-weeks) below |
| Revise one concept quickly | Read the **TL;DR** and **Test yourself** sections of that lesson |
| Practise full designs | [Case studies](#case-studies-hld) |
| Prepare for LLD / machine-coding rounds | [Low-Level Design](#low-level-design-lld) |

### The interview framework (keep this in your head)

```mermaid
flowchart LR
    A[Clarify<br/>requirements] --> B[Estimate<br/>scale] --> C[API &<br/>data model] --> D[High-level<br/>design] --> E[Deep dives &<br/>bottlenecks] --> F[Trade-offs &<br/>wrap-up]
```

Details: [How to approach a design problem](Introduction/1.%20What%20is%20System%20Design.md#6-how-to-approach-a-design-problem) · [Back-of-the-envelope estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md)

---

## Learning path

```mermaid
flowchart TB
    F["1. Foundations"] --> N["2. Networking"]
    N --> LB["3. Load Balancing"]
    LB --> DB["4. Databases"]
    DB --> C["5. Caching"]
    C --> M["6. Messaging"]
    M --> DS["7. Distributed Systems"]
    DS --> R["8. Reliability Patterns"]
    R --> AP["9. Architecture Patterns"]
    AP --> CS["Case Studies"]
    F -.-> LLD["Low-Level Design<br/>(parallel track)"]
```
---

### 1. Foundations ✅
*[Chapter overview & checklist →](Introduction/README.md)*

| # | Lesson | Key ideas |
|---|---|---|
| 1.1 | [What is System Design?](Introduction/1.%20What%20is%20System%20Design.md) | HLD vs LLD, FRs vs NFRs, building blocks, interview framework |
| 1.2 | [Monolith vs Microservices](Introduction/2.%20Monolithic%20and%20Microservices%20Systems.md) | Modular monolith, database-per-service, strangler fig, distributed-systems fallacies |
| 1.3 | [Scalability](Introduction/3.%20Scalability.md) | Scale up vs out, tier-by-tier scaling playbook, auto scaling |
| 1.4 | [Availability](Introduction/4.%20Availability.md) | Nines, series/parallel maths, SLI/SLO/SLA, multi-AZ, active-active vs active-passive |
| 1.5 | [Reliability & Fault Tolerance](Introduction/5.%20Reliability.md) | SPOFs, timeouts, retries with jitter, circuit breakers, bulkheads |
| 1.6 | [Consistency Models](Introduction/6.%20Consistency.md) | Strong → causal → session → eventual, quorums (`R + W > N`) |
| 1.7 | [CAP Theorem & PACELC](Introduction/7.%20CAP%20Theorem.md) | CP vs AP during partitions, why "CA" is a trap, latency vs consistency |
| 1.8 | [Concurrency & Parallelism](Introduction/8.%20Concurrency%20and%20Parallelism.md) | Race conditions, double-booking fixes, server concurrency models, Amdahl's law |
| 1.9 | [Latency vs Throughput](Introduction/9.%20Latency%20vs%20Throughput.md) | Percentiles, tail latency, latency numbers, Little's Law |
| 1.10 | [Idempotency & Statelessness](Introduction/10.%20Idempotency%20and%20Statelessness.md) | Idempotency keys, at-least-once + idempotent consumers, sessions, JWT trade-offs |
| 1.11 | [Back-of-the-Envelope Estimation](Introduction/11.%20Back-of-the-Envelope%20Estimation.md) | QPS, storage, bandwidth, cache and server sizing (worked example) |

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

---

## Case studies (HLD)

| Design | Level | Status |
|---|---|---|
| [A Real-World System Architecture](High%20Level%20Designs/Services/A%20Real%20World%20System%20Architecture.md) | Beginner | 📝 |
| [URL Shortener](High%20Level%20Designs/Services/Design%20a%20URL%20Shortener.md) | Beginner | 📝 |
| [Unique ID Generator](High%20Level%20Designs/Services/Design%20a%20Unique%20ID%20Generator.md) | Beginner | 📝 |
| [OTP Service](High%20Level%20Designs/Services/Design%20a%20OTP%20Service.md) | Beginner | 📝 |
| [Sign-up System](High%20Level%20Designs/Services/Design%20a%20SignUp%20System.md) | Beginner | 📝 |
| [Consistent Hashing](High%20Level%20Designs/Services/Design%20Consistent%20Hashing.md) | Intermediate | 📝 |
| Rate Limiter · Notification System · Chat App (WhatsApp) · News Feed (Twitter) · Distributed Cache | Intermediate | 🚧 |
| Video Streaming (YouTube) · Ride Sharing (Uber) · File Storage (Dropbox) · E-commerce · Payment System | Advanced | 🚧 |

All case studies will follow the same template: **requirements → estimation → API → data model → high-level design → deep dives → bottlenecks → trade-offs**.

---

## Low-Level Design (LLD)

| Topic | Status |
|---|---|
| [LLD Roadmap](LLD_Roadmap.md) | 📝 |
| [SOLID Principles (Java)](SOLID%20Principles/SOLID%20Principles%20in%20Java.md) | 📝 |
| OOP fundamentals · Design patterns · UML · LLD problems (Parking Lot, Elevator, BookMyShow…) | 🚧 |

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

Found a mistake or want to add a topic? Open an issue or a pull request. New lessons should follow the lesson format above.

---

*For educational purposes* |
*Ben Gregory John, 2026*
