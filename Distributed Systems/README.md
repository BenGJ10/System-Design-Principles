# Chapter 7: Distributed Systems

What changes when your system runs on many machines that talk over an unreliable network: partial failures, clocks that disagree, detecting dead nodes, electing leaders, reaching consensus, quorums, merging conflicting writes, committing across databases, distributed locks and unique IDs.

**Total time:** ~10.5 hours. **Prerequisites:** [Foundations](../Introduction/README.md) (especially Consistency and CAP), [Databases](../Databases/README.md) (Replication and Sharding), [Messaging](../Messaging%20and%20Processing/README.md) (helpful for lesson 8).

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (friends planning a trip by text, a wedding "I do", a meeting-room booking, cinema tickets), a diagram and the new words explained. Read that first, then the deeper sections.

![Silence is ambiguous: four reasons for no reply](diagrams/no-reply-ambiguity.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [What Makes Distributed Systems Hard](1.%20What%20Makes%20Distributed%20Systems%20Hard.md) | Explain partial failure, unreliable networks and clocks, process pauses and failure models; use timeouts sensibly | 55 min |
| 2 | [Time and Clocks](2.%20Time%20and%20Clocks.md) | Explain clock skew and NTP; use monotonic clocks; apply Lamport and vector clocks; describe TrueTime | 55 min |
| 3 | [Failure Detection and Gossip](3.%20Failure%20Detection%20and%20Gossip.md) | Design heartbeats and timeouts; explain phi accrual and SWIM; use gossip for membership | 45 min |
| 4 | [Leader Election](4.%20Leader%20Election.md) | Explain why majorities prevent split brain; elect leaders with etcd/ZooKeeper leases; fence old leaders | 50 min |
| 5 | [Consensus and Raft](5.%20Consensus%20and%20Raft.md) | Explain the consensus problem, Raft's terms, elections, log replication and commit rules, and its costs | 70 min |
| 6 | [Quorums and Replication Protocols](6.%20Quorums%20and%20Replication%20Protocols.md) | Choose N, R and W; explain read repair, hinted handoff and Merkle-tree anti-entropy; know quorum limits | 55 min |
| 7 | [Conflict Resolution and CRDTs](7.%20Conflict%20Resolution%20and%20CRDTs.md) | Avoid conflicts; know when last-write-wins is safe; use CRDT counters and sets | 55 min |
| 8 | [Two-Phase Commit](8.%20Two-Phase%20Commit.md) | Walk through 2PC; explain blocking and why distributed databases replicate the coordinator; compare with sagas | 45 min |
| 9 | [Distributed Locks and Leases](9.%20Distributed%20Locks%20and%20Leases.md) | Build an efficiency lock with Redis; use fencing tokens for correctness; avoid locks with constraints | 50 min |
| 10 | [Unique ID Generation](10.%20Unique%20ID%20Generation.md) | Compare auto-increment, UUIDv4, UUIDv7/ULID, Snowflake and range allocation | 45 min |
| 11 | [Consistent Hashing](11.%20Consistent%20Hashing.md) | Explain why `hash % N` breaks; place keys on a ring with virtual nodes and replicas; compare hash slots and rendezvous hashing | 45 min |
| 12 | [Probabilistic Data Structures](12.%20Probabilistic%20Data%20Structures.md) | Use Bloom filters, HyperLogLog, Count-Min sketches and Top-K; state their error and memory | 50 min |

---

## Chapter checklist

- [ ] I can explain why "no reply" doesn't mean "didn't happen", and what that means for retries
- [ ] I can explain why wall-clock timestamps from different machines can't order events
- [ ] I can state the Lamport clock rules and what vector clocks add
- [ ] I can explain the trade-off in choosing a failure-detection timeout
- [ ] I can explain why clusters are odd-sized and why the minority side stops during a partition
- [ ] I can describe Raft's election and log replication, and when an entry is committed
- [ ] I can pick N, R and W for a leaderless store and explain R + W > N
- [ ] I can choose between avoiding conflicts, last-write-wins and CRDTs for a given piece of data
- [ ] I can explain why 2PC blocks and when sagas are the better choice
- [ ] I can explain fencing tokens using the GC-pause scenario
- [ ] I can choose an ID scheme for a high-volume, sharded system
- [ ] I can explain why consistent hashing moves only about 1/N of keys, and what virtual nodes add
- [ ] I can size a Bloom filter and explain why it never gives a false "no"

---

## Diagrams

| Diagram | Used in |
|---|---|
| [Four reasons for no reply](diagrams/no-reply-ambiguity.svg) | What Makes Distributed Systems Hard |
| [Clock skew and last-write-wins](diagrams/clock-skew-lww.svg) · [Lamport clocks](diagrams/lamport-clocks.svg) | Time and Clocks |
| [Heartbeat timeline](diagrams/heartbeat-timeline.svg) · [Gossip rounds](diagrams/gossip-rounds.svg) | Failure Detection and Gossip |
| [Split brain](diagrams/split-brain.svg) · [ZooKeeper election](diagrams/zk-election.svg) | Leader Election |
| [Raft log replication](diagrams/raft-log-replication.svg) | Consensus and Raft |
| [Quorum overlap](diagrams/quorum-overlap.svg) · [Merkle trees](diagrams/merkle-tree.svg) | Quorums and Replication Protocols |
| [CRDT counter](diagrams/g-counter.svg) | Conflict Resolution and CRDTs |
| [2PC blocking](diagrams/2pc-blocking.svg) | Two-Phase Commit |
| [Snowflake ID layout](diagrams/snowflake-bits.svg) | Unique ID Generation |
| [Hash ring](diagrams/hash-ring.svg) | Consistent Hashing |
| [Bloom filter](diagrams/bloom-filter.svg) | Probabilistic Data Structures |

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/distributed.py`](../tools/diagrams/distributed.py).

[← Chapter 6: Messaging](../Messaging%20and%20Processing/README.md) · [Back to the main guide](../README.md) · [Chapter 8: Reliability Patterns →](../Reliability%20Patterns/README.md)
