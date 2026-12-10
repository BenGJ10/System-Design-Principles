# Chapter 1: Foundations of System Design

The vocabulary and the trade-offs that every other chapter builds on. Do this chapter first, in order.

**Total time:** ~7–8 hours of focused study (roughly one week at 1 hour/day).

![Anatomy of a typical web system](diagrams/building-blocks.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|---|---|---|---|
| 1 | [What is System Design?](1.%20What%20is%20System%20Design.md) | Tell HLD from LLD, write FRs and NFRs, name the building blocks, follow a 6-step interview framework | 45 min |
| 2 | [Monolith vs Microservices](2.%20Monolithic%20and%20Microservices%20Systems.md) | Choose between a monolith, a modular monolith and microservices, and plan a strangler-fig migration | 45 min |
| 3 | [Scalability](3.%20Scalability.md) | Compare scale-up and scale-out and apply the tier-by-tier scaling playbook | 40 min |
| 4 | [Availability](4.%20Availability.md) | Compute nines and series/parallel availability; define SLI/SLO/SLA; design multi-AZ | 45 min |
| 5 | [Reliability & Fault Tolerance](5.%20Reliability.md) | Find SPOFs; apply timeouts, retries with jitter, circuit breakers and bulkheads | 45 min |
| 6 | [Consistency Models](6.%20Consistency.md) | Pick strong, causal, session or eventual consistency for each kind of data; use `R + W > N` | 50 min |
| 7 | [CAP Theorem & PACELC](7.%20CAP%20Theorem.md) | Explain CP vs AP correctly (and why "CA" is a trap) | 35 min |
| 8 | [Concurrency & Parallelism](8.%20Concurrency%20and%20Parallelism.md) | Prevent race conditions and double-booking; pick a server concurrency model | 40 min |
| 9 | [Latency vs Throughput](9.%20Latency%20vs%20Throughput.md) | Use percentiles and Little's Law; know the latency numbers | 40 min |
| 10 | [Idempotency & Statelessness](10.%20Idempotency%20and%20Statelessness.md) | Design safe retries with idempotency keys; externalize session state | 40 min |
| 11 | [Back-of-the-Envelope Estimation](11.%20Back-of-the-Envelope%20Estimation.md) | Estimate QPS, storage, bandwidth, cache size and server count, and draw design conclusions | 40 min |

---

## How each lesson is laid out

Every lesson follows the same structure, so you always know where to look:

1. **TL;DR**: the one paragraph to remember
2. **Why it matters**: the problem it solves
3. **How it works**: explanation + diagram
4. **Types / trade-offs**: comparison tables
5. **Real-world examples**: named technologies and companies
6. **Interview angle**: how it comes up and what a strong answer sounds like
7. **Test yourself**: questions with collapsible answers (try before you peek)

---

## Chapter checklist

Tick these off in your fork (or copy them to your notes) once you can explain each one **without looking**:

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

- Architecture diagrams with AWS icons live in [`diagrams/`](diagrams/) as **two files each**:
  - `*.svg`: what GitHub displays.
  - `*.drawio`: the **editable source**. Open it at [app.diagrams.net](https://app.diagrams.net) (*File → Open from → Device*) or with the **Draw.io Integration** extension in VS Code. After editing, export it as SVG with the same name to update the picture.
- Flowcharts, sequence diagrams and state machines are written in **Mermaid** inside the Markdown, so GitHub renders them and you can edit them as text.

---

**Next chapter →** [Networking](../Networking/1.%20Networking%20Basics.md) · [Back to the main guide](../README.md)
