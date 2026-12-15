# Chapter 2: Networking

How a request gets from a user's device to your servers and back, and the protocols, proxies and API styles you design with along the way.

**Total time:** ~10–11 hours (about two weeks at 1 hour/day). **Prerequisite:** [Chapter 1: Foundations](../Introduction/README.md), at least [Lesson 0: How Web Applications Work](../Introduction/0.%20How%20Web%20Applications%20Work.md).

**Never studied networking?** That's fine. Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy, a diagram and the new words explained. Read that first, then the deeper sections.

![What happens when you open https://example.com](diagrams/request-journey.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Networking Basics](1.%20Networking%20Basics.md) | Explain networks, IP addresses, ports and packets; trace a request end to end; explain CIDR, NAT and VPC subnets | 55 min |
| 2 | [OSI and TCP/IP Model](2.%20OSI%20and%20TCP-IP%20Model.md) | Explain why networking is layered; place protocols and devices on layers; explain L4 vs L7 | 45 min |
| 3 | [TCP vs UDP (and QUIC)](3.%20TCP%20vs%20UDP.md) | Explain what happens when a packet is lost; choose a transport; explain handshakes, HOL blocking, QUIC | 55 min |
| 4 | [HTTP and HTTPS](4.%20HTTP%20and%20HTTPS.md) | Read a raw HTTP exchange; use status codes and headers well; compare HTTP/1.1, 2 and 3; explain what TLS protects | 65 min |
| 5 | [Domain Name System](5.%20Domain%20Name%20System.md) | Explain how a name becomes an IP, caching and TTLs; use DNS for geo routing and failover | 50 min |
| 6 | [Content Delivery Network](6.%20Content%20Delivery%20Network.md) | Explain why distance costs time; decide what to cache; set Cache-Control; invalidate safely | 50 min |
| 7 | [Forward and Reverse Proxy](7.%20Forward%20and%20Reverse%20Proxy.md) | Tell forward from reverse proxies and LBs; avoid common proxy gotchas | 45 min |
| 8 | [API Gateway](8.%20API%20Gateway.md) | Explain why many services need one front door; put cross-cutting concerns in a gateway; apply BFF | 45 min |
| 9 | [API Communication Styles](9.%20API%20Communication%20Styles.md) | Explain serialization; choose REST, gRPC, GraphQL or SOAP and justify it | 60 min |
| 10 | [RESTful API Design](10.%20RESTful%20API%20Design.md) | Model resources and methods; design pagination, versioning, errors and async jobs | 55 min |
| 11 | [Real-Time Communication](11.%20Real-Time%20Communication.md) | Explain polling vs push; choose polling, SSE, WebSockets or webhooks; scale persistent connections | 55 min |
| 12 | [Virtualization vs Containerization](12.%20Virtualization%20vs%20Containerization.md) | Explain what problem containers solve; compare VMs, containers, Kubernetes and serverless | 45 min |

---

## Diagrams in this chapter

| Diagram | Used in |
|---|---|
| [IP and ports](diagrams/ip-and-ports.svg) · [Packet journey](diagrams/packet-journey.svg) · [Request journey](diagrams/request-journey.svg) | Networking Basics |
| [Layers as envelopes](diagrams/encapsulation-nesting.svg) | OSI and TCP/IP |
| [TCP vs UDP delivery](diagrams/tcp-vs-udp-delivery.svg) · [Head-of-line blocking](diagrams/hol-blocking.svg) | TCP vs UDP |
| [HTTP vs HTTPS](diagrams/http-vs-https.svg) · [TLS termination](diagrams/tls-termination.svg) | HTTP and HTTPS |
| [DNS lookup and caches](diagrams/dns-lookup-caches.svg) · [DNS resolution](diagrams/dns-resolution.svg) · [DNS geo routing](diagrams/dns-geo-routing.svg) | DNS |
| [Near vs far](diagrams/cdn-near-vs-far.svg) · [CDN edge](diagrams/cdn-edge.svg) | CDN |
| [What is a proxy](diagrams/what-is-a-proxy.svg) · [Forward vs reverse proxy](diagrams/forward-vs-reverse-proxy.svg) | Proxies |
| [One front door](diagrams/gateway-front-door.svg) · [API gateway](diagrams/api-gateway.svg) | API Gateway |
| [Serialization](diagrams/serialization.svg) · [REST vs GraphQL](diagrams/rest-vs-graphql.svg) | API Communication Styles |
| [REST resources](diagrams/rest-resources.svg) · [Offset vs cursor](diagrams/offset-vs-cursor.svg) | RESTful API Design |
| [Polling vs push](diagrams/polling-vs-push.svg) · [WebSocket scaling](diagrams/websocket-scaling.svg) | Real-Time Communication |
| [Works on my machine](diagrams/works-on-my-machine.svg) · [VM vs container stacks](diagrams/vm-vs-container-stack.svg) | Virtualization vs Containerization |

Each `.svg` has a matching editable `.drawio` in [`diagrams/`](diagrams/). They're generated from [`tools/diagrams/networking.py`](../tools/diagrams/networking.py) and [`networking_basics.py`](../tools/diagrams/networking_basics.py).

---

## Chapter checklist

- [ ] I can explain what an IP address, a port and a packet are, using the building-and-flat analogy
- [ ] I can explain why a video call uses UDP but a payment uses TCP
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
