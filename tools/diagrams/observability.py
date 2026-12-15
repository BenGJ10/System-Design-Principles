"""Diagrams for Observability/ (chapter 10)."""
from gen import Diagram

CHAPTER_DIR = "Observability"
HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
BLUE = "#2563EB"
PURPLE = "#7C3AED"
GREY = "#545B64"
INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=12)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=12)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=12)
BLUEBOX = dict(fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, align="left", size=12)
PURPBOX = dict(fill="#F5F3FF", stroke="#C4B5FD", color="#4C1D95", header=True, align="left", size=12)
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=12)


def c(st):
    return dict(st, align="center")


def anchor(d, k, x, y, color="#94A3B8"):
    d.box(k, x - 1, y - 1, 2, 2, "", fill=color, stroke=color)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("three-pillars", "One request, three kinds of signal", 1000, 500,
                "Ben's checkout request is slow. Metrics say that something is wrong, traces say where, logs say why.")
    d.node("u", "user", 40, 200, "Ben clicks\n\"Pay\"")
    d.node("svc", "server", 200, 200, "Checkout\nservice")
    d.edge("u", "svc", color=GREY)
    rows = [("m", "metrics", 95, "Metrics: numbers over time", "checkout_requests_total{status=\"500\"} 37\ncheckout_latency_seconds p99 = 4.2", BLUEBOX,
             "Is something wrong? How bad?\nCheap, kept for months, alert on these"),
            ("t", "trace", 215, "Traces: the request's path", "checkout 4.2 s → payments 3.9 s\n  → bank-api 3.8 s (timeout)", PURPBOX,
             "Where is the time going?\nWhich service is at fault?"),
            ("l", "log", 335, "Logs: detailed events", "ERROR payment declined: bank timeout\ntrace_id=7f3a order=9142 user=ben", WARN,
             "Why exactly did it fail?\nFull detail for one event")]
    for k, icon, y, title, body, st, q in rows:
        d.node(k, icon, 360, y, "", size=48)
        d.box(k + "b", 430, y - 8, 300, 64, f"{title}\n{body}", **dict(st, mono=False))
        d.box(k + "q", 750, y - 8, 220, 64, q, **INFO)
        d.edge("svc", k, color=GREY, dashed=True)
    d.box("k", 30, 425, 940, 55, "The three are linked: the alert on the metric links to example traces; each trace span links to the logs with the same trace_id.\nTogether they let you ask new questions about a problem you didn't predict. That's what makes a system observable.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("log-pipeline", "A logging pipeline", 1000, 440,
                "Services write structured logs to stdout. An agent on each node ships them through a buffer to a store you can search.")
    for i in range(3):
        d.node(f"s{i}", "server", 40, 90 + i * 95, f"service {i + 1}\n(JSON to stdout)", size=44)
    d.node("ag", "worker", 230, 185, "Agent on each node\n(Fluent Bit, Vector,\nOTel Collector)")
    d.node("q", "broker", 420, 185, "Buffer (Kafka)\noptional, absorbs\nspikes")
    d.node("pr", "processor", 590, 185, "Processing\nparse, drop noise,\nmask PII, sample")
    d.node("st", "db", 760, 110, "Hot store, 7–30 days\n(Elasticsearch,\nLoki, ClickHouse)")
    d.node("ar", "bucket", 760, 270, "Archive, months–years\n(object storage)")
    d.node("ui", "eye", 900, 110, "Search and\ndashboards", size=48)
    for i in range(3):
        d.edge(f"s{i}", "ag", color=GREY)
    d.edge("ag", "q", color=BLUE)
    d.edge("q", "pr", color=BLUE)
    d.edge("pr", "st", color=GOOD)
    d.edge("pr", "ar", color=GREY, dashed=True)
    d.edge("st", "ui", color=GOOD)
    d.box("ex", 30, 375, 940, 45, '{"ts":"2026-03-04T10:15:02Z","level":"ERROR","service":"payments","trace_id":"7f3a…","order_id":9142,"msg":"bank timeout","duration_ms":3800}', **dict(CODE, size=11))
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("metrics-pipeline", "Metrics with Prometheus: scrape, store, graph, alert", 1000, 450,
                "Each service exposes its current counters at /metrics. Prometheus pulls them every 15 s and stores them as time series.")
    for i, name in enumerate(["orders", "payments", "node exporter"]):
        d.node(f"s{i}", "server" if i < 2 else "cpu", 40, 85 + i * 100, f"{name}\n/metrics", size=44)
    d.node("p", "metrics", 280, 185, "Prometheus\nscrape + store\n(time-series DB)")
    d.node("g", "analytics", 520, 95, "Grafana\ndashboards")
    d.node("a", "alert", 520, 275, "Alertmanager\ngroup, route,\nsilence")
    d.node("pg", "bell", 720, 275, "On-call\n(PagerDuty, Slack)")
    for i in range(3):
        d.edge("p", f"s{i}", "pull" if i == 0 else "", color=BLUE)
    d.edge("p", "g", "PromQL", color=GOOD)
    d.edge("p", "a", "alert rules", color=HOT)
    d.edge("a", "pg", color=HOT)
    d.box("q", 680, 80, 290, 150, "PromQL examples\nrate(http_requests_total{status=~\"5..\"}[5m])\n  / rate(http_requests_total[5m])\n\nhistogram_quantile(0.99,\n  rate(latency_seconds_bucket[5m]))", **dict(CODE, header=False, size=11))
    d.box("k", 30, 385, 940, 45, "At large scale, long-term storage moves to Thanos, Mimir or VictoriaMetrics. Push-based alternatives: StatsD, OTLP to a collector.", **INFO)
    d.write(OUT)

    d = Diagram("latency-percentiles", "Why averages hide the pain: latency percentiles", 1000, 450,
                "1,000 requests to the product page. Most are fast; a few are very slow. The average looks fine.")
    buckets = [("0–50", 420), ("50–100", 310), ("100–200", 160), ("200–400", 60), ("0.4–1 s", 30), ("1–2 s", 12), ("2–5 s", 8)]
    x0, base = 90, 330
    for i, (label, n) in enumerate(buckets):
        h = n * 0.55
        st = dict(fill="#BFDBFE", stroke=BLUE, color="#1E3A8A") if i < 4 else dict(fill="#FECACA", stroke=BAD, color="#7F1D1D")
        d.box(f"b{i}", x0 + i * 85, base - h, 60, h, "", **st)
        d.note(x0 + i * 85 + 30, base - h - 8, str(n), size=11, anchor="middle")
        d.note(x0 + i * 85 + 30, base + 18, label, size=11, anchor="middle")
    d.box("ax", 70, base, 600, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.note(370, base + 40, "latency (ms unless marked)", size=11, anchor="middle")
    d.box("stats", 700, 90, 270, 220, "The same 1,000 requests\naverage: about 140 ms   looks fine\np50 (median): about 60 ms\np90: about 230 ms\np99: about 1.8 s   1 in 100 requests\np99.9: about 4 s\n\nA page making 20 backend calls\nhits at least one p99-slow call\non about 1 in 5 loads.", **INFO)
    d.box("k", 30, 385, 940, 45, "Track p50, p95 and p99 (from histograms), not averages. Alert on the high percentiles your users feel.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("trace-waterfall", "A distributed trace: where did the 1.2 seconds go?", 1000, 470,
                "Each box is a span: one unit of work with a start, a duration and a parent. All share trace_id 7f3a.")
    x0, scale = 260, 0.55  # px per ms

    def X(ms):
        return x0 + ms * scale
    spans = [("GET /checkout (api-gateway)", 0, 1200, 0, BLUEBOX),
             ("checkout-service: placeOrder", 10, 1180, 1, BLUEBOX),
             ("inventory: reserve (gRPC)", 25, 90, 2, OKBOX),
             ("SELECT stock (postgres)", 35, 40, 3, OKBOX),
             ("payments: charge (gRPC)", 120, 1040, 2, BADBOX),
             ("bank-api: authorize (HTTP)", 140, 1000, 3, BADBOX),
             ("INSERT order (postgres)", 1165, 20, 2, OKBOX)]
    for i, (name, start, dur, depth, st) in enumerate(spans):
        y = 95 + i * 40
        d.note(30 + depth * 14, y + 19, name, size=11, color="#0F172A")
        w = max(dur * scale, 6)
        d.box(f"s{i}", X(start), y + 4, w, 24, f"{dur} ms" if w > 60 else "", **dict(st, align="center", size=11))
        if w <= 60:
            if X(start) + w > 900:
                d.note(X(start) - 6, y + 21, f"{dur} ms", size=11, color="#166534", weight="bold", anchor="end")
            else:
                d.note(X(start) + w + 6, y + 21, f"{dur} ms", size=11, color="#166534", weight="bold")
    for ms in range(0, 1300, 200):
        d.note(X(ms), 395, f"{ms} ms", size=10, anchor="middle")
    d.box("axis", X(0), 380, 1250 * scale, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.box("k", 30, 410, 940, 45, "83% of the time is the bank API call inside payments. Inventory and the database are fast. Without the trace, every team would suspect its own service.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("error-budget", "An error budget over 30 days", 1000, 470,
                "SLO: 99.9% of checkout requests succeed over 30 days. That allows 0.1% to fail: the error budget. Bars show budget left.")
    remaining = [100, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 54, 52, 51, 50, 49, 48, 47, 46, 45, 44, 43, 42, 41, 40, 39, 38, 37, 36, 35]
    x0, base, bw = 80, 330, 28
    for i, r in enumerate(remaining):
        h = r * 2.2
        if r > 50:
            st = dict(fill="#BBF7D0", stroke=GOOD, color="#14532D")
        elif r > 25:
            st = dict(fill="#FDE68A", stroke="#D97706", color="#78350F")
        else:
            st = dict(fill="#FECACA", stroke=BAD, color="#7F1D1D")
        d.box(f"b{i}", x0 + i * (bw + 2), base - h, bw, h, "", **st)
        if i % 5 == 0 or i == 29:
            d.note(x0 + i * (bw + 2) + bw / 2, base + 18, f"day {i + 1}", size=10, anchor="middle")
    d.box("ax", x0 - 10, base, 30 * (bw + 2) + 10, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.note(x0 - 14, base - 220 + 4, "100%", size=10, anchor="end")
    d.note(x0 - 14, base - 110 + 4, "50%", size=10, anchor="end")
    d.box("inc", x0 + 11 * 30 - 20, 70, 230, 44, "Day 12: bad deploy, 35% of the\nbudget burned in 2 hours", **c(BADBOX))
    d.box("k1", 30, 380, 455, 70, "Budget left → ship features, take risks,\nrun chaos experiments.", **OKBOX)
    d.box("k2", 515, 380, 455, 70, "Budget nearly gone → slow down: freeze risky releases,\nspend time on reliability until it recovers.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("incident-timeline", "The life of an incident", 1000, 450,
                "Payments start failing at 14:02. What happens next, and which numbers teams track.")
    steps = [("14:02", "Starts", "bad config pushed", BADBOX), ("14:06", "Detected", "burn-rate alert pages\nthe on-call (Jerome)", WARN),
             ("14:09", "Triage", "incident declared,\nroles assigned", BLUEBOX), ("14:21", "Mitigated", "config rolled back,\nerrors drop to 0", OKBOX),
             ("15:30", "Resolved", "root cause fixed,\nmonitoring normal", OKBOX), ("+3 days", "Postmortem", "blameless review,\naction items", PURPBOX)]
    for i, (t, title, body, st) in enumerate(steps):
        x = 30 + i * 160
        d.box(f"s{i}", x, 95, 145, 95, f"{title}\n{body}", **c(st))
        d.note(x + 72, 215, t, size=12, anchor="middle", color="#0F172A", weight="bold")
        if i:
            d.edge(f"s{i - 1}", f"s{i}", color=GREY)
    bands = [("MTTD: time to detect, 4 min", 0, 1, "#FEF3C7", "#D97706"), ("MTTA: to acknowledge", 1, 2, "#DBEAFE", BLUE),
             ("MTTM: time to mitigate, 19 min (what users feel)", 0, 3, "#DCFCE7", GOOD), ("MTTR: to fully resolve, 88 min", 0, 4, "#F1F5F9", GREY)]
    for i, (label, a, b, fill, stroke) in enumerate(bands):
        x1 = 30 + a * 160 + 72
        x2 = 30 + b * 160 + 72
        d.box(f"band{i}", x1, 240 + i * 34, x2 - x1, 26, label, fill=fill, stroke=stroke, color="#0F172A", size=11, header=True)
    d.box("k", 30, 385, 940, 45, "First priority is mitigation (roll back, fail over, turn off a flag), not finding the root cause. Users care about the green bar.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("deploy-strategies", "Three ways to roll out a new version", 1000, 480,
                "v1 is running. v2 is ready. How do users move from one to the other?")
    d.group("r", "panel", 30, 75, 300, 280, "Rolling update")
    for row, (lab, n2) in enumerate([("start", 0), ("step 2", 2), ("done", 5)]):
        y = 115 + row * 78
        d.note(45, y + 22, lab, size=11)
        for i in range(5):
            st = dict(fill="#BBF7D0", stroke=GOOD, color="#14532D") if i < n2 else dict(fill="#DBEAFE", stroke=BLUE, color="#1E3A8A")
            d.box(f"r{row}{i}", 100 + i * 44, y, 38, 38, "v2" if i < n2 else "v1", header=True, size=11, **st)
    d.group("b", "panel", 350, 75, 300, 280, "Blue-green")
    d.node("bl", "lb", 476, 105, "router", size=44)
    d.box("blue", 370, 220, 120, 70, "Blue: v1\n(idle after switch,\nkept for rollback)", fill="#DBEAFE", stroke=BLUE, color="#1E3A8A", header=True, size=11)
    d.box("green", 510, 220, 120, 70, "Green: v2\nfull copy, tested,\nnow live", fill="#BBF7D0", stroke=GOOD, color="#14532D", header=True, size=11)
    d.edge("bl", "blue", color="#94A3B8", dashed=True)
    d.edge("bl", "green", "100%", color=GOOD, width=2.5)
    d.group("c", "panel", 670, 75, 300, 280, "Canary")
    d.node("cl", "lb", 796, 105, "router", size=44)
    d.box("cv1", 690, 220, 150, 70, "v1: 95%", fill="#DBEAFE", stroke=BLUE, color="#1E3A8A", header=True, size=12)
    d.box("cv2", 860, 220, 90, 70, "v2: 5%\nwatched", fill="#BBF7D0", stroke=GOOD, color="#14532D", header=True, size=11)
    d.edge("cl", "cv1", "95%", color=BLUE)
    d.edge("cl", "cv2", "5%", color=GOOD)
    d.note(820, 320, "healthy → 25% → 50% → 100%", size=11, anchor="middle")
    d.box("k1", 30, 375, 300, 85, "Replaces instances a few at a\ntime. Cheap, the default in\nKubernetes. v1 and v2 run\ntogether during the rollout.", **c(INFO))
    d.box("k2", 350, 375, 300, 85, "Instant switch and instant\nrollback. Needs double capacity\nwhile both exist.", **c(BLUEBOX))
    d.box("k3", 670, 375, 300, 85, "Real users test v2 with a small\nblast radius. Needs good metrics\nto compare v1 and v2.", **c(OKBOX))
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("cicd-pipeline", "A CI/CD pipeline from commit to production", 1000, 470,
                "Every change takes the same automated path. Each stage is a gate: fail it and the change stops there.")
    stages = [("git", "git", "Commit + pull\nrequest review"), ("build", "package", "Build once:\ncontainer image\napp:9f2c1e"),
              ("test", "bug", "Unit, integration,\nsecurity scans"), ("reg", "disk", "Push image to\nregistry (immutable)"),
              ("stg", "deploy", "Deploy to staging,\nend-to-end tests"), ("prod", "deploy", "Production:\ncanary 5% → 100%")]
    for i, (k, icon, label) in enumerate(stages):
        d.node(k, icon, 45 + i * 160, 110, label)
        if i:
            d.edge(stages[i - 1][0], k, color=GREY)
    d.group("ci", "plain", 25, 80, 470, 140, "Continuous integration (every commit)")
    d.group("cd", "plain", 505, 80, 470, 140, "Continuous delivery / deployment")
    d.node("mon", "metrics", 825, 262, "Watch SLOs and\nerror rates")
    d.node("rb", "undo", 610, 262, "Automatic\nrollback")
    d.edge("prod", "mon", color=GOOD)
    d.edge("mon", "rb", "errors up", color=BAD)
    d.box("k1", 30, 270, 500, 80, "Fast feedback: CI should finish in about 10 minutes.\nThe same image moves through every stage; only config\ndiffers (build once, deploy many).", **INFO)
    d.box("k2", 30, 370, 940, 75, "Continuous delivery: every change is releasable and goes to production with one click.\nContinuous deployment: it goes automatically if every gate passes. GitOps: the desired state lives in Git\nand a controller (Argo CD, Flux) makes the cluster match it.", **OKBOX)
    d.write(OUT)
