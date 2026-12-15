# Chapter 4: Databases and Storage

How data is modelled, kept correct, made fast, copied, split across machines, and matched to the right kind of store.

**Total time:** ~11 hours. **Prerequisites:** [Foundations](../Introduction/README.md), at least [Lesson 0: How Web Applications Work](../Introduction/0.%20How%20Web%20Applications%20Work.md).

**Never used a database?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a register, a book index, a library with branches, a coat check), a diagram and the new words explained. Read that first, then the deeper sections.

![The same idea stored five ways](diagrams/data-models.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Database Types: SQL vs NoSQL](1.%20Database%20Types.md) | Explain what a database is, tables, rows, keys and CRUD; know the key-value, document, wide-column and graph families | 60 min |
| 2 | [ACID and Transactions](2.%20ACID%20and%20Transactions.md) | Explain transactions and ACID in everyday terms; isolation levels and anomalies; prevent lost updates and double-booking | 60 min |
| 3 | [Database Indexing](3.%20Database%20Indexing.md) | Explain why an index is fast (the book analogy); B-trees, composite indexes and their costs; read EXPLAIN | 55 min |
| 4 | [Database Normalization](4.%20Database%20Normalization.md) | Explain primary and foreign keys and table relationships; spot anomalies; normalize to 3NF | 55 min |
| 5 | [Database Denormalization](5.%20Database%20Denormalization.md) | Explain what a JOIN does; denormalize hot reads safely; keep copies in sync | 45 min |
| 6 | [Database Replication](6.%20Database%20Replication.md) | Explain why databases keep copies; design primary-replica setups; handle lag and failover | 60 min |
| 7 | [Database Partitioning](7.%20Database%20Partitioning.md) | Tell partitioning from sharding; partition by range, list or hash; use partition pruning | 45 min |
| 8 | [Database Sharding](8.%20Database%20Sharding.md) | Explain when one server isn't enough; choose a shard key and strategy; handle hot keys and resharding | 65 min |
| 9 | [Database Federation](9.%20Database%20Federation.md) | Split databases by function; handle cross-database queries | 35 min |
| 10 | [Block, File and Object Storage](10.%20Block%20File%20and%20Object%20Storage.md) | Tell block, file and object storage apart; store files in object storage with pre-signed URLs and a CDN | 40 min |
| 11 | [Choosing the Right Database](11.%20Choosing%20the%20Right%20Database.md) | Start from access patterns; pick and justify stores for a design; separate OLTP from OLAP | 50 min |
| 12 | [Search and Inverted Indexes](12.%20Search%20and%20Inverted%20Indexes.md) | Explain inverted indexes, text analysis and BM25 ranking; feed a search engine from the database with CDC | 55 min |
| 13 | [Geospatial Indexing](13.%20Geospatial%20Indexing.md) | Answer "what's nearby?" with geohash, quadtrees, S2/H3 or PostGIS; handle moving objects like drivers | 50 min |

---

## Chapter checklist

- [ ] I can explain what a database does, and the four CRUD operations in SQL
- [ ] I can explain why an index makes a lookup fast, using the book analogy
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
- [ ] I can sketch an inverted index and keep a search index in sync with the database
- [ ] I can design a "nearby places" query with geohash and neighbour cells

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/databases.py`](../tools/diagrams/databases.py) and [`databases_basics.py`](../tools/diagrams/databases_basics.py).

[← Chapter 3: Load Balancing](../Load%20Balancing/README.md) · [Back to the main guide](../README.md) · [Chapter 5: Caching →](../Caching/README.md)
