# Chapter 4: Databases and Storage

How data is modelled, kept correct, made fast, copied, split across machines, and matched to the right kind of store.

**Total time:** ~8 hours. **Prerequisites:** [Foundations](../Introduction/README.md).

![The same idea stored five ways](diagrams/data-models.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Database Types: SQL vs NoSQL](1.%20Database%20Types.md) | Explain tables and keys; know the key-value, document, wide-column and graph families | 45 min |
| 2 | [ACID and Transactions](2.%20ACID%20and%20Transactions.md) | Explain ACID, isolation levels and anomalies; prevent lost updates and double-booking | 50 min |
| 3 | [Database Indexing](3.%20Database%20Indexing.md) | Explain B-trees, composite indexes and their costs; read EXPLAIN | 45 min |
| 4 | [Database Normalization](4.%20Database%20Normalization.md) | Spot anomalies; normalize to 3NF | 45 min |
| 5 | [Database Denormalization](5.%20Database%20Denormalization.md) | Denormalize hot reads safely; keep copies in sync | 35 min |
| 6 | [Database Replication](6.%20Database%20Replication.md) | Design primary-replica setups; handle lag and failover; compare topologies | 50 min |
| 7 | [Database Partitioning](7.%20Database%20Partitioning.md) | Partition by range, list or hash; use partition pruning | 35 min |
| 8 | [Database Sharding](8.%20Database%20Sharding.md) | Choose a shard key and strategy; handle hot keys and resharding | 55 min |
| 9 | [Database Federation](9.%20Database%20Federation.md) | Split databases by function; handle cross-database queries | 25 min |
| 10 | [Block, File and Object Storage](10.%20Block%20File%20and%20Object%20Storage.md) | Store files in object storage with pre-signed URLs and a CDN | 30 min |
| 11 | [Choosing the Right Database](11.%20Choosing%20the%20Right%20Database.md) | Pick and justify stores for a design; separate OLTP from OLAP | 40 min |

---

## Chapter checklist

- [ ] I can explain primary keys, foreign keys and JOINs
- [ ] I can name the four NoSQL families with an example and use case for each
- [ ] I can explain each letter of ACID and the read-committed vs serializable trade-off
- [ ] I can prevent a lost update in two different ways
- [ ] I can design composite indexes using the left-prefix rule
- [ ] I can normalize a table to 3NF and explain when to denormalize
- [ ] I can explain replication lag and read-your-writes
- [ ] I can pick a shard key and explain consistent hashing
- [ ] I can design file uploads with object storage and pre-signed URLs
- [ ] I can choose databases for a system and justify each one

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/databases.py`](../tools/diagrams/databases.py).

[← Chapter 3: Load Balancing](../Load%20Balancing/README.md) · [Back to the main guide](../README.md) · [Chapter 5: Caching →](../Caching/README.md)
