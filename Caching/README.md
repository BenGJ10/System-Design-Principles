# Chapter 5: Caching

How to make reads fast and take load off your databases: where caches live, how data gets in and out of them, and how to keep them fresh and reliable.

**Total time:** ~6 hours. **Prerequisites:** [Foundations](../Introduction/README.md) and [Databases](../Databases/README.md).

**New to caching?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a fridge and a supermarket, a sticky note and an address book, a best-before date), a diagram and the new words explained. Read that first, then the deeper sections.

![Cache hit vs cache miss](diagrams/cache-hit-miss.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Introduction to Caching](1.%20Introduction%20to%20Caching.md) | Explain caching with the fridge analogy and why memory is so much faster; hits, misses, hit ratio and TTLs; decide what to cache | 55 min |
| 2 | [Types of Caching](2.%20Types%20of%20Caching.md) | Place caches at the right layers; explain why local caches can disagree; choose local vs distributed | 45 min |
| 3 | [Cache Read and Write Strategies](3.%20Cache%20Read%20and%20Write%20Strategies.md) | Explain why a cache goes stale after a write; use cache-aside, read-through, write-through, write-back and write-around correctly | 55 min |
| 4 | [Cache Eviction Policies](4.%20Cache%20Eviction%20Policies.md) | Tell eviction from expiry; choose LRU, LFU or others; implement an O(1) LRU; configure Redis eviction | 45 min |
| 5 | [Cache Invalidation](5.%20Cache%20Invalidation.md) | Reason about how long data stays stale; keep caches fresh with TTLs, delete-on-write and CDC; handle races | 55 min |
| 6 | [Common Caching Problems](6.%20Common%20Caching%20Problems.md) | Explain why a cache failure can overload the database; prevent stampedes, penetration, avalanches, hot keys and big keys | 50 min |
| 7 | [Distributed Caching with Redis and Memcached](7.%20Distributed%20Caching%20with%20Redis%20and%20Memcached.md) | Explain what Redis and Memcached are; use Redis data structures; scale with Redis Cluster or consistent hashing | 60 min |

---

## Chapter checklist

- [ ] I can explain caching to a non-engineer with the fridge analogy
- [ ] I can explain the difference between eviction and expiry
- [ ] I can compute how hit ratio changes database load
- [ ] I can name the cache layers from browser to database
- [ ] I can explain cache-aside step by step, and why "update DB, then delete key" is the default
- [ ] I know when write-back is acceptable and when it's dangerous
- [ ] I can implement an LRU cache in O(1)
- [ ] I can describe the stale-set race and one mitigation
- [ ] I can prevent a cache stampede and cache penetration
- [ ] I can design leaderboards, rate limiters and sessions with Redis
- [ ] I can explain how Redis Cluster shards keys

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/caching.py`](../tools/diagrams/caching.py) and [`caching_basics.py`](../tools/diagrams/caching_basics.py).

[← Chapter 4: Databases](../Databases/README.md) · [Back to the main guide](../README.md) · [Chapter 6: Messaging →](../Messaging%20and%20Processing/README.md)
