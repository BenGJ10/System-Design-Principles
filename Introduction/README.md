# Chapter 1: Foundations of System Design

The vocabulary and the trade-offs that every other chapter builds on. Do this chapter first, in order.

**New to backend development?** Start with [Lesson 0: How Web Applications Work](0.%20How%20Web%20Applications%20Work.md). It explains clients, servers, APIs and databases from zero. After that, every lesson opens with a **"Start here: the basics"** section (plain-English explanations, analogies and a diagram) before the deeper material.

**Total time:** ~10–11 hours of focused study (roughly two weeks at 1 hour/day).

![Anatomy of a typical web system](diagrams/building-blocks.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|---|---|---|---|
| 0 | [How Web Applications Work](0.%20How%20Web%20Applications%20Work.md) | Explain clients, servers, requests, APIs and databases; follow one request end to end; know the core vocabulary | 45 min |
| 1 | [What is System Design?](1.%20What%20is%20System%20Design.md) | Tell HLD from LLD, write FRs and NFRs, name the building blocks, follow a 6-step interview framework | 60 min |
| 2 | [Monolith vs Microservices](2.%20Monolithic%20and%20Microservices%20Systems.md) | Choose between a monolith, a modular monolith and microservices, and plan a strangler-fig migration | 55 min |
| 3 | [Scalability](3.%20Scalability.md) | Explain what overload looks like; compare scale-up and scale-out; apply the tier-by-tier scaling playbook | 50 min |
| 4 | [Availability](4.%20Availability.md) | Spot single points of failure; compute nines and series/parallel availability; define SLI/SLO/SLA; design multi-AZ | 55 min |
| 5 | [Reliability & Fault Tolerance](5.%20Reliability.md) | Tell faults from failures; apply timeouts, retries with jitter, circuit breakers and bulkheads | 55 min |
| 6 | [Consistency Models](6.%20Consistency.md) | Explain why stale reads happen; pick strong, session or eventual consistency for each kind of data | 60 min |
| 7 | [CAP Theorem & PACELC](7.%20CAP%20Theorem.md) | Explain network partitions and CP vs AP correctly (and why "CA" is a trap) | 45 min |
| 8 | [Concurrency & Parallelism](8.%20Concurrency%20and%20Parallelism.md) | Tell processes from threads; prevent race conditions and double-booking; pick a server concurrency model | 55 min |
| 9 | [Latency vs Throughput](9.%20Latency%20vs%20Throughput.md) | Tell latency, throughput and bandwidth apart; use percentiles and Little's Law; know the latency numbers | 55 min |
| 10 | [Idempotency & Statelessness](10.%20Idempotency%20and%20Statelessness.md) | Design safe retries with idempotency keys; externalize session state | 55 min |
| 11 | [Back-of-the-Envelope Estimation](11.%20Back-of-the-Envelope%20Estimation.md) | Estimate QPS, storage, bandwidth, cache size and server count, and draw design conclusions | 55 min |

---

## How each lesson is laid out

Every lesson follows the same structure, so you always know where to look:

1. **TL;DR**: the one paragraph to remember
2. **Start here: the basics**: the idea in plain English, with an analogy, a diagram and the new words explained
3. **Why it matters**: the problem it solves
4. **How it works**: explanation + diagram
5. **Types / trade-offs**: comparison tables
6. **Real-world examples**: named technologies and companies
7. **Interview angle**: how it comes up and what a strong answer sounds like
8. **Test yourself**: questions with collapsible answers (try before you peek)

---

## Chapter checklist

Tick these off in your fork (or copy them to your notes) once you can explain each one **without looking**:

- [ ] I can explain what happens, step by step, when a user taps a button in an app
- [ ] I can explain the difference between a process and a thread, and between latency and throughput
- [ ] I can list 5 non-functional requirements and the question each one answers
- [ ] I can explain when a modular monolith beats microservices
- [ ] I can say why horizontal scaling requires stateless servers
- [ ] I know the downtime allowed by 99.9%, 99.99% and 99.999%
- [ ] I can calculate the availability of components in series and in parallel
- [ ] I can draw a circuit breaker's state machine
- [ ] I can explain read-your-writes and `R + W > N`
- [ ] I can explain CAP correctly, including why "CA" doesn't apply to distributed systems
- [ ] I can prevent double-booking in SQL two different ways
- [ ] I can apply Little's Law and explain why p99 matters
- [ ] I can design an idempotent payment API
- [ ] I can estimate QPS, storage and bandwidth for a photo app in under 5 minutes

---

## About the diagrams

- Architecture diagrams (AWS icons for cloud parts, plain icons for everything else) live in [`diagrams/`](diagrams/) as **two files each**:
  - `*.svg`: what GitHub displays.
  - `*.drawio`: the **editable source**. Open it at [app.diagrams.net](https://app.diagrams.net) (*File → Open from → Device*) or with the **Draw.io Integration** extension in VS Code. After editing, export it as SVG with the same name to update the picture.
- Flowcharts, sequence diagrams and state machines are written in **Mermaid** inside the Markdown, so GitHub renders them and you can edit them as text.

---

**Next chapter →** [Networking](../Networking/README.md) · [Back to the main guide](../README.md)
