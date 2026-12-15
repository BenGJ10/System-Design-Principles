# Chapter 10: Observability

How to see what a running system is doing and keep changing it safely: logs, metrics and traces, SLOs and alerting, handling incidents, rolling out new versions without downtime, and the CI/CD pipelines that get code to production.

**Total time:** ~6.5 hours. **Prerequisites:** [Foundations](../Introduction/README.md) (especially Availability), [Reliability Patterns](../Reliability%20Patterns/README.md); [Architecture Patterns](../Architecture%20Patterns/README.md) is helpful for lessons 4 and 7.

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (a car dashboard, a ship's logbook, a fitness tracker, a parcel tracking number, a train timetable, a fire brigade, an assembly line), a diagram and the new words explained. Read that first, then the deeper sections.

![One request, three kinds of signal](diagrams/three-pillars.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Observability Basics](1.%20Observability%20Basics.md) | Tell monitoring from observability; use metrics, traces and logs together; know OpenTelemetry | 45 min |
| 2 | [Logging](2.%20Logging.md) | Write structured logs with trace IDs; build a logging pipeline; keep secrets out and costs down | 45 min |
| 3 | [Metrics](3.%20Metrics.md) | Use counters, gauges and histograms; apply RED and USE; read percentiles; avoid high cardinality | 50 min |
| 4 | [Distributed Tracing](4.%20Distributed%20Tracing.md) | Read a trace waterfall; propagate context across services and queues; choose head or tail sampling | 45 min |
| 5 | [SLOs and Alerting](5.%20SLOs%20and%20Alerting.md) | Choose SLIs for user journeys; set SLOs; page on burn rate; write an error budget policy | 50 min |
| 6 | [Incident Management](6.%20Incident%20Management.md) | Run an incident with clear roles; mitigate first; write a blameless postmortem; track MTTD and MTTR | 45 min |
| 7 | [Deployment Strategies](7.%20Deployment%20Strategies.md) | Compare rolling, blue-green and canary; use dark launches; migrate schemas with expand–contract | 55 min |
| 8 | [CI/CD](8.%20CI%20CD.md) | Design a pipeline from commit to production; build once, deploy everywhere; use IaC and GitOps | 45 min |

---

## Chapter checklist

- [ ] I can explain what metrics, logs and traces are each best at, and how trace IDs link them
- [ ] I can write a structured log line with the right fields and no secrets
- [ ] I can explain why averages hide slow requests and read p50, p95 and p99
- [ ] I can list RED metrics for a service and USE metrics for a resource
- [ ] I can explain why `user_id` must never be a metric label
- [ ] I can explain how a trace continues across HTTP calls and Kafka messages
- [ ] I can define an SLI and SLO for a user journey and calculate its error budget
- [ ] I can explain a multi-window burn-rate alert
- [ ] I can describe the incident commander's role and why mitigation comes first
- [ ] I can choose between rolling, blue-green and canary deployments
- [ ] I can rename a database column without downtime using expand–contract
- [ ] I can sketch a CI/CD pipeline with automatic rollback

---

## Diagrams

| Diagram | Used in |
|---|---|
| [Three kinds of signal](diagrams/three-pillars.svg) | Observability Basics |
| [Logging pipeline](diagrams/log-pipeline.svg) | Logging |
| [Prometheus pipeline](diagrams/metrics-pipeline.svg) · [Latency percentiles](diagrams/latency-percentiles.svg) | Metrics |
| [Trace waterfall](diagrams/trace-waterfall.svg) | Distributed Tracing |
| [Error budget](diagrams/error-budget.svg) | SLOs and Alerting |
| [Incident timeline](diagrams/incident-timeline.svg) | Incident Management |
| [Rolling, blue-green and canary](diagrams/deploy-strategies.svg) | Deployment Strategies |
| [CI/CD pipeline](diagrams/cicd-pipeline.svg) | CI/CD |

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/observability.py`](../tools/diagrams/observability.py).

[← Chapter 9: Architecture Patterns](../Architecture%20Patterns/README.md) · [Back to the main guide](../README.md) · [Chapter 11: Security →](../Security/README.md)
