# Chapter 6: Messaging and Async Processing

How services hand off work and share events without waiting for each other, and how to keep that reliable: queues, pub/sub, delivery guarantees, Kafka, event-driven design, the outbox, sagas, and batch vs stream processing.

**Total time:** ~10 hours. **Prerequisites:** [Foundations](../Introduction/README.md), [Databases](../Databases/README.md).

![Synchronous call chain vs asynchronous with a queue](diagrams/sync-vs-async.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Message Queues](1.%20Message%20Queues.md) | Decide what goes async; explain producers, consumers, acks and visibility timeouts; size a worker fleet | 60 min |
| 2 | [Publish–Subscribe](2.%20Pub%20Sub%20Model.md) | Fan out events durably (one queue per subscriber); design good events | 45 min |
| 3 | [Delivery Guarantees and Ordering](3.%20Delivery%20Guarantees%20and%20Ordering.md) | Explain at-most/at-least/effectively-once; build idempotent consumers; choose ordering keys | 60 min |
| 4 | [Retries, Dead-Letter Queues and Backpressure](4.%20Retries%20Dead%20Letter%20Queues%20and%20Backpressure.md) | Retry with backoff and jitter; run a DLQ; scale consumers; apply backpressure | 50 min |
| 5 | [Background Jobs and Task Queues](5.%20Background%20Jobs%20and%20Task%20Queues.md) | Design background, delayed and scheduled jobs with Celery/Sidekiq/BullMQ-style tools | 40 min |
| 6 | [Apache Kafka Deep Dive](6.%20Apache%20Kafka%20Deep%20Dive.md) | Explain topics, partitions, offsets, consumer groups, replication and compaction | 75 min |
| 7 | [Choosing a Message Broker](7.%20Choosing%20a%20Message%20Broker.md) | Pick SQS, RabbitMQ, Kafka, SNS, EventBridge or Redis for a use case | 40 min |
| 8 | [Event-Driven Architecture](8.%20Event%20Driven%20Architecture.md) | Use events vs commands; apply event sourcing, CQRS, choreography and orchestration | 70 min |
| 9 | [Transactional Outbox and CDC](9.%20Transactional%20Outbox%20and%20CDC.md) | Avoid dual writes; publish reliably; use CDC for caches, search and analytics | 45 min |
| 10 | [Sagas and Distributed Transactions](10.%20Sagas%20and%20Distributed%20Transactions.md) | Compare 2PC with sagas; design compensations and handle the lack of isolation | 60 min |
| 11 | [Batch and Stream Processing](11.%20Batch%20and%20Stream%20Processing.md) | Choose batch vs stream; explain windows, event time, Lambda vs Kappa | 60 min |

---

## Chapter checklist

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

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/messaging.py`](../tools/diagrams/messaging.py).

[← Chapter 5: Caching](../Caching/README.md) · [Back to the main guide](../README.md)
