# Chapter 6: Messaging and Async Processing

How services hand off work and share events without waiting for each other, and how to keep that reliable: queues, pub/sub, delivery guarantees, Kafka, event-driven design, the outbox, sagas, and batch vs stream processing.

**Total time:** ~11–12 hours. **Prerequisites:** [Foundations](../Introduction/README.md), [Databases](../Databases/README.md).

**New to asynchronous systems?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a restaurant ticket rail, a newsletter, a bathtub, a dry-cleaner, a ledger with bookmarks), a diagram and the new words explained. Read that first, then the deeper sections.

![Synchronous call chain vs asynchronous with a queue](diagrams/sync-vs-async.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Message Queues](1.%20Message%20Queues.md) | Explain sync vs async with the ticket-rail analogy; decide what goes async; explain acks and visibility timeouts; size a worker fleet | 70 min |
| 2 | [Publish–Subscribe](2.%20Pub%20Sub%20Model.md) | Tell a queue from a topic; fan out events durably (one queue per subscriber); design good events | 55 min |
| 3 | [Delivery Guarantees and Ordering](3.%20Delivery%20Guarantees%20and%20Ordering.md) | Explain why duplicates happen; at-most/at-least/effectively-once; build idempotent consumers; choose ordering keys | 70 min |
| 4 | [Retries, Dead-Letter Queues and Backpressure](4.%20Retries%20Dead%20Letter%20Queues%20and%20Backpressure.md) | Tell transient from permanent failures; retry with backoff and jitter; run a DLQ; apply backpressure | 60 min |
| 5 | [Background Jobs and Task Queues](5.%20Background%20Jobs%20and%20Task%20Queues.md) | Explain why background jobs make apps faster; design background, delayed and scheduled jobs | 50 min |
| 6 | [Apache Kafka Deep Dive](6.%20Apache%20Kafka%20Deep%20Dive.md) | Explain the log-vs-queue idea; topics, partitions, offsets, consumer groups, replication and compaction | 85 min |
| 7 | [Choosing a Message Broker](7.%20Choosing%20a%20Message%20Broker.md) | Recognise the three broker families; pick SQS, RabbitMQ, Kafka, SNS, EventBridge or Redis for a use case | 50 min |
| 8 | [Event-Driven Architecture](8.%20Event%20Driven%20Architecture.md) | Tell commands from events; apply event sourcing, CQRS, choreography and orchestration | 80 min |
| 9 | [Transactional Outbox and CDC](9.%20Transactional%20Outbox%20and%20CDC.md) | Explain the dual-write problem; publish reliably with an outbox; use CDC for caches, search and analytics | 55 min |
| 10 | [Sagas and Distributed Transactions](10.%20Sagas%20and%20Distributed%20Transactions.md) | Explain why there's no global transaction; compare 2PC with sagas; design compensations | 70 min |
| 11 | [Batch and Stream Processing](11.%20Batch%20and%20Stream%20Processing.md) | Choose batch vs stream by how fresh results must be; explain windows, event time, Lambda vs Kappa | 70 min |

---

## Chapter checklist

- [ ] I can explain synchronous vs asynchronous communication with an everyday analogy
- [ ] I can tell a command from an event
- [ ] I can decide which steps of a request should be asynchronous, and why
- [ ] I can explain what happens when a consumer crashes before acking
- [ ] I can make a consumer idempotent with a dedup table in the same transaction
- [ ] I can choose an ordering key and explain per-partition ordering
- [ ] I can design retries with backoff and jitter, a DLQ and redrive
- [ ] I can explain Kafka partitions, consumer groups, offsets and `acks=all`
- [ ] I can choose between SQS, RabbitMQ and Kafka with reasons
- [ ] I can explain event sourcing, CQRS, choreography and orchestration
- [ ] I can explain the dual-write problem and fix it with an outbox
- [ ] I can design a saga with compensations for an order workflow
- [ ] I can pick batch or stream processing and explain windows and late events

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/messaging.py`](../tools/diagrams/messaging.py) and [`messaging_basics.py`](../tools/diagrams/messaging_basics.py).

[← Chapter 5: Caching](../Caching/README.md) · [Back to the main guide](../README.md) · [Chapter 7: Distributed Systems →](../Distributed%20Systems/README.md)
