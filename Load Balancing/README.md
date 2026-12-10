# Chapter 3: Load Balancing

How traffic is spread across many servers, how broken servers are detected and avoided, and how users around the world reach the right region.

**Total time:** ~4 hours. **Prerequisites:** [Foundations](../Introduction/README.md) and [Networking](../Networking/README.md).

![What a load balancer does](diagrams/lb-overview.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Load Balancing Basics](1.%20Load%20Balancing%20Basics.md) | Explain what an LB does, why it's needed and where it sits | 35 min |
| 2 | [Types of Load Balancers](2.%20Types%20of%20Load%20Balancers.md) | Choose L4 vs L7, and hardware vs software vs cloud; explain DNS and client-side balancing | 40 min |
| 3 | [Load Balancing Algorithms](3.%20Load%20Balancing%20Algorithms.md) | Pick round robin, least connections, hashing or power of two choices for a workload | 45 min |
| 4 | [Health Checks and Failover](4.%20Health%20Checks%20and%20Failover.md) | Configure health checks, draining and slow start; make the LB itself redundant | 40 min |
| 5 | [Sticky Sessions](5.%20Sticky%20Sessions.md) | Explain session affinity and why stateless servers are better | 25 min |
| 6 | [Global Load Balancing](6.%20Global%20Load%20Balancing.md) | Route users to the nearest healthy region; reason about RTO/RPO | 35 min |
| 7 | [Load Balancer vs Reverse Proxy vs API Gateway](7.%20Load%20Balancer%20vs%20Reverse%20Proxy%20vs%20API%20Gateway.md) | Tell the three apart and place them on a request path | 20 min |

---

## Chapter checklist

- [ ] I can explain how a request reaches one of many servers through a load balancer
- [ ] I can say when to use an L4 and when to use an L7 load balancer
- [ ] I can match round robin, least connections and hashing to workloads
- [ ] I can explain why `hash % N` breaks when servers change, and what consistent hashing does
- [ ] I can set sensible health-check settings and explain connection draining
- [ ] I can make the load balancer itself highly available
- [ ] I can explain why sticky sessions are a last resort
- [ ] I can design multi-region routing and explain active-active vs active-passive

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/load_balancing.py`](../tools/diagrams/load_balancing.py).

[← Chapter 2: Networking](../Networking/README.md) · [Back to the main guide](../README.md) · [Chapter 4: Databases →](../Databases/README.md)
