# Chapter 2: Networking

How a request gets from a user's device to your servers and back, and the protocols, proxies and API styles you design with along the way.

**Total time:** ~8 hours (about a week at 1 hour/day). **Prerequisite:** [Chapter 1: Foundations](../Introduction/README.md).

![What happens when you open https://example.com](diagrams/request-journey.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Networking Basics](1.%20Networking%20Basics.md) | Trace a request end to end; explain IPs, CIDR, NAT, ports, VPC subnets | 40 min |
| 2 | [OSI and TCP/IP Model](2.%20OSI%20and%20TCP-IP%20Model.md) | Place protocols and devices on layers; explain L4 vs L7 | 30 min |
| 3 | [TCP vs UDP (and QUIC)](3.%20TCP%20vs%20UDP.md) | Choose a transport; explain handshakes, HOL blocking, QUIC | 40 min |
| 4 | [HTTP and HTTPS](4.%20HTTP%20and%20HTTPS.md) | Use status codes and headers well; compare HTTP/1.1, 2 and 3; explain TLS and where to terminate it | 50 min |
| 5 | [Domain Name System](5.%20Domain%20Name%20System.md) | Explain resolution and TTLs; use DNS for geo routing and failover | 40 min |
| 6 | [Content Delivery Network](6.%20Content%20Delivery%20Network.md) | Decide what to cache; set Cache-Control; invalidate safely | 40 min |
| 7 | [Forward and Reverse Proxy](7.%20Forward%20and%20Reverse%20Proxy.md) | Tell forward from reverse proxies and LBs; avoid common proxy gotchas | 30 min |
| 8 | [API Gateway](8.%20API%20Gateway.md) | Put cross-cutting concerns in a gateway; apply BFF | 35 min |
| 9 | [API Communication Styles](9.%20API%20Communication%20Styles.md) | Choose REST, gRPC, GraphQL or SOAP and justify it | 45 min |
| 10 | [RESTful API Design](10.%20RESTful%20API%20Design.md) | Design resources, pagination, versioning, errors and async jobs | 45 min |
| 11 | [Real-Time Communication](11.%20Real-Time%20Communication.md) | Choose polling, SSE, WebSockets or webhooks; scale persistent connections | 45 min |
| 12 | [Virtualization vs Containerization](12.%20Virtualization%20vs%20Containerization.md) | Compare VMs, containers, Kubernetes and serverless | 30 min |

---

## Diagrams in this chapter

| Diagram | Used in |
|---|---|
| [Request journey](diagrams/request-journey.svg) | Networking Basics |
| [TLS termination](diagrams/tls-termination.svg) | HTTP and HTTPS |
| [DNS resolution](diagrams/dns-resolution.svg) · [DNS geo routing](diagrams/dns-geo-routing.svg) | DNS |
| [CDN edge](diagrams/cdn-edge.svg) | CDN |
| [Forward vs reverse proxy](diagrams/forward-vs-reverse-proxy.svg) | Proxies |
| [API gateway](diagrams/api-gateway.svg) | API Gateway |
| [WebSocket scaling](diagrams/websocket-scaling.svg) | Real-Time Communication |

Each `.svg` has a matching editable `.drawio` in [`diagrams/`](diagrams/). They're generated from [`tools/diagrams/networking.py`](../tools/diagrams/networking.py).

---

## Chapter checklist

- [ ] I can explain every step between typing a URL and seeing the page
- [ ] I can compute the size of a CIDR block and explain public vs private subnets
- [ ] I know what an L4 vs an L7 load balancer can and can't do
- [ ] I can explain head-of-line blocking and how HTTP/3 avoids it
- [ ] I can sketch the TLS 1.3 handshake and choose where to terminate TLS
- [ ] I can explain DNS TTL trade-offs and latency-based routing
- [ ] I can write Cache-Control headers for static assets, HTML and private data
- [ ] I can explain the difference between a reverse proxy, a load balancer and an API gateway
- [ ] I can justify REST vs gRPC vs GraphQL for a given client
- [ ] I can design a paginated, versioned, idempotent REST API
- [ ] I can scale a WebSocket chat service to millions of connections
- [ ] I can compare VMs, containers and functions

---

[← Chapter 1: Foundations](../Introduction/README.md) · [Back to the main guide](../README.md) · [Chapter 3: Load Balancing →](../Load%20Balancing/1.%20Load%20Balancing%20Basics.md)
