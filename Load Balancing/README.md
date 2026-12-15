# Chapter 3: Load Balancing

How traffic is spread across many servers, how broken servers are detected and avoided, and how users around the world reach the right region.

**Total time:** ~6–7 hours. **Prerequisites:** [Foundations](../Introduction/README.md) and [Networking](../Networking/README.md).

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (supermarket counters, a pizza chain, a hotel front desk), a diagram and the new words explained. Read that first, then the deeper sections.

![What a load balancer does](diagrams/lb-overview.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Load Balancing Basics](1.%20Load%20Balancing%20Basics.md) | Explain what an LB does with the checkout-counter analogy, why servers must be stateless, and where LBs sit | 50 min |
| 2 | [Types of Load Balancers](2.%20Types%20of%20Load%20Balancers.md) | Explain what L4 and L7 load balancers can see; choose L4 vs L7, and hardware vs software vs cloud | 50 min |
| 3 | [Load Balancing Algorithms](3.%20Load%20Balancing%20Algorithms.md) | Explain why taking turns isn't always fair; pick round robin, least connections, hashing or power of two choices | 60 min |
| 4 | [Health Checks and Failover](4.%20Health%20Checks%20and%20Failover.md) | Explain how health checks remove and re-add servers; configure draining and slow start; make the LB itself redundant | 50 min |
| 5 | [Sticky Sessions](5.%20Sticky%20Sessions.md) | Explain what a session is, session affinity, and why a shared session store is better | 40 min |
| 6 | [Global Load Balancing](6.%20Global%20Load%20Balancing.md) | Explain why products run in several regions; route users to the nearest healthy one; reason about RTO/RPO | 45 min |
| 7 | [Load Balancer vs Reverse Proxy vs API Gateway](7.%20Load%20Balancer%20vs%20Reverse%20Proxy%20vs%20API%20Gateway.md) | Tell the three apart by the question each answers, and place them on a request path | 35 min |
| 8 | [Auto Scaling](8.%20Auto%20Scaling.md) | Pick a scaling metric and policy; handle warm-up, cooldowns and flapping; know what doesn't scale automatically | 50 min |

---

## Chapter checklist

- [ ] I can explain a load balancer to a non-engineer using the supermarket analogy
- [ ] I can explain how a request reaches one of many servers through a load balancer
- [ ] I can say when to use an L4 and when to use an L7 load balancer
- [ ] I can match round robin, least connections and hashing to workloads
- [ ] I can explain why `hash % N` breaks when servers change, and what consistent hashing does
- [ ] I can set sensible health-check settings and explain connection draining
- [ ] I can make the load balancer itself highly available
- [ ] I can explain why sticky sessions are a last resort
- [ ] I can design multi-region routing and explain active-active vs active-passive
- [ ] I can configure an auto scaling group and explain why it needs headroom

---

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/load_balancing.py`](../tools/diagrams/load_balancing.py) and [`load_balancing_basics.py`](../tools/diagrams/load_balancing_basics.py).

[← Chapter 2: Networking](../Networking/README.md) · [Back to the main guide](../README.md) · [Chapter 4: Databases →](../Databases/README.md)
