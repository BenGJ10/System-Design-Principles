"""Diagrams for Architecture Patterns/ (chapter 9)."""
from gen import Diagram

CHAPTER_DIR = "Architecture Patterns"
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
GREYBOX = dict(fill="#F1F5F9", stroke="#CBD5E1", color="#64748B", header=True, align="left", size=12, dashed=True)


def c(st):
    return dict(st, align="center")


def anchor(d, k, x, y, color="#94A3B8"):
    d.box(k, x - 1, y - 1, 2, 2, "", fill=color, stroke=color)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("monolith-vs-microservices", "One application, three ways to split it", 1000, 470,
                "The same online shop as a monolith, as a modular monolith, and as microservices.")
    cols = [("Monolith", 30, "panel"), ("Modular monolith", 355, "panel"), ("Microservices", 680, "panel")]
    for title, x, kind in cols:
        d.group("g" + title[:3], kind, x, 75, 290, 260, title)
    # monolith
    d.box("m1", 55, 115, 240, 130, "One codebase, one deploy\norders · payments · catalog · users\nall mixed together, calling\neach other's code freely", **c(BADBOX))
    d.node("mdb", "db", 147, 260, "one database", size=40)
    # modular monolith
    for i, name in enumerate(["Orders", "Payments", "Catalog", "Users"]):
        d.box(f"mm{i}", 375 + (i % 2) * 130, 115 + (i // 2) * 65, 120, 52, f"{name}\nmodule", **c(BLUEBOX))
    d.node("mmdb", "db", 472, 260, "one database,\nown tables each", size=40)
    # microservices
    for i, name in enumerate(["Orders", "Payments", "Catalog", "Users"]):
        x = 700 + (i % 2) * 140
        y = 110 + (i // 2) * 110
        d.node(f"ms{i}", "server", x + 10, y, f"{name}", size=40)
        d.node(f"msd{i}", "db", x + 70, y, "own DB", size=40)
    d.box("k1", 30, 355, 290, 95, "Simplest to build, test and run.\nBut everything ships together and\none team's change can break all.", **c(WARN))
    d.box("k2", 355, 355, 290, 95, "Still one deploy, but with clear\nboundaries between modules.\nThe usual best starting point.", **c(OKBOX))
    d.box("k3", 680, 355, 290, 95, "Teams deploy and scale independently.\nCost: network calls, distributed data,\nand far more to operate.", **c(BLUEBOX))
    d.write(OUT)

    d = Diagram("layered-vs-hexagonal", "Layered vs hexagonal (ports and adapters)", 1000, 470,
                "Both keep business rules apart from technical details. Hexagonal makes the core depend on nothing outside it.")
    d.group("l", "panel", 30, 75, 455, 290, "Layered (n-tier)")
    layers = [("Presentation: controllers, views", BLUEBOX), ("Business logic: services, rules", OKBOX),
              ("Data access: repositories, ORM", PURPBOX), ("Database", INFO)]
    for i, (t, st) in enumerate(layers):
        d.box(f"l{i}", 60, 110 + i * 62, 395, 48, t, **c(st))
        if i:
            d.edge(f"l{i - 1}", f"l{i}", color=GREY)
    d.group("h", "panel", 515, 75, 455, 290, "Hexagonal: the core in the middle")
    d.box("core", 650, 175, 185, 90, "Domain core\nplace order, apply discount\n(no framework, no SQL)", **c(OKBOX))
    adapters = [("aw", 540, 105, "REST controller"), ("ac", 540, 295, "CLI / tests"),
                ("adb", 815, 105, "Postgres adapter"), ("apay", 815, 295, "Payment API adapter")]
    for k, x, y, t in adapters:
        d.box(k, x, y, 140, 46, t, **c(BLUEBOX if x < 700 else PURPBOX))
    d.edge("aw", "core", "port", color=BLUE)
    d.edge("ac", "core", "port", color=BLUE)
    d.edge("core", "adb", "port", color=PURPLE)
    d.edge("core", "apay", "port", color=PURPLE)
    d.box("k1", 30, 385, 455, 65, "Each layer only calls the one below. Easy to learn;\nthe risk is business rules leaking into controllers or SQL.", **WARN)
    d.box("k2", 515, 385, 455, 65, "The core defines interfaces (ports); adapters plug in.\nSwap Postgres or test without a database easily.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("bounded-contexts", "Bounded contexts: one word, different meanings", 1000, 470,
                "\"Product\" means something different to each part of the business. Each context gets its own model and, usually, its own service.")
    ctx = [("Catalog context", 30, "Product\n  name, description\n  photos, category\n  price shown to buyers", BLUEBOX),
           ("Inventory context", 355, "StockItem (a product here)\n  SKU, warehouse\n  quantity on hand\n  reorder level", OKBOX),
           ("Shipping context", 680, "Parcel item (a product here)\n  SKU, weight\n  dimensions\n  fragile? hazardous?", PURPBOX)]
    for i, (title, x, body, st) in enumerate(ctx):
        d.group(f"c{i}", "panel", x, 75, 290, 220, title)
        d.box(f"b{i}", x + 20, 110, 250, 165, body, **st)
    anchor(d, "a0", 320, 190)
    anchor(d, "a1", 355, 190)
    anchor(d, "a2", 645, 190)
    anchor(d, "a3", 680, 190)
    d.edge("a0", "a1", color=GREY)
    d.edge("a2", "a3", color=GREY)
    d.note(337, 182, "SKU", size=11, anchor="middle", color=GREY)
    d.note(662, 182, "SKU", size=11, anchor="middle", color=GREY)
    d.box("k1", 30, 315, 940, 60, "Contexts share only an identifier (the SKU) and talk through events such as ProductPublished or StockReserved.\nNo context reads another's tables; each team can change its own model freely.", **INFO)
    d.box("k2", 30, 390, 940, 60, "A good service boundary usually follows a bounded context: one team, one model, one database.\nOne giant shared Product class used by every team is the classic sign of boundaries in the wrong place.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("service-discovery", "Service discovery: how callers find healthy instances", 1000, 480,
                "Instances come and go (deploys, autoscaling, crashes), so their addresses can't be hard-coded.")
    d.group("a", "panel", 30, 75, 455, 300, "Client-side discovery")
    d.node("ac", "server", 60, 200, "Orders service\n(has a client library)", size=48)
    d.node("ar", "registry", 230, 100, "Registry\n(Consul, Eureka)", size=48)
    for i in range(3):
        d.node(f"ap{i}", "server", 395, 125 + i * 80, f"payments {i + 1}", size=40)
    d.edge("ac", "ar", "1. look up", color=GREY, dashed=True)
    d.edge("ac", "ap1", "2. call one directly", color=GOOD)
    d.group("b", "panel", 515, 75, 455, 300, "Server-side discovery")
    d.node("bc", "server", 540, 200, "Orders service", size=48)
    d.node("blb", "lb", 690, 200, "LB / Kubernetes\nService (DNS name)", size=48)
    d.node("br", "registry", 690, 95, "Registry", size=40)
    for i in range(3):
        d.node(f"bp{i}", "server", 880, 125 + i * 80, f"payments {i + 1}", size=40)
        d.edge("blb", f"bp{i}", color=GOOD)
    d.edge("bc", "blb", "payments.svc", color=BLUE)
    d.edge("br", "blb", color=GREY, dashed=True)
    d.box("k1", 30, 395, 455, 65, "Instances register themselves and send heartbeats.\nThe client picks one: no extra hop, but every language\nneeds the library.", **INFO)
    d.box("k2", 515, 395, 455, 65, "The caller uses one stable name; the platform routes.\nSimple clients, one extra hop. The Kubernetes default.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("feature-flag-rollout", "Shipping code dark, then turning it on gradually", 1000, 450,
                "The new checkout is deployed but hidden behind a flag. The flag service decides who sees it, without a deploy.")
    d.node("fs", "flag", 60, 150, "Flag service\nnew_checkout", size=52)
    d.box("rule", 30, 250, 200, 120, "rules (evaluated\nin the app, cached):\nstaff → on\n5% of users → on\neveryone else → off", **dict(CODE, size=12))
    stages = [("Day 1", "staff only", "#DBEAFE", 2), ("Day 2", "5% of users", "#BFDBFE", 5), ("Day 4", "25%", "#93C5FD", 25),
              ("Day 6", "100%", "#60A5FA", 100)]
    for i, (day, who, fill, pct) in enumerate(stages):
        x = 290 + i * 172
        h = 30 + pct * 1.6
        d.box(f"s{i}", x, 250 - h + 120, 140, h, f"{who}", fill=fill, stroke=BLUE, color="#1E3A8A", header=True, size=12)
        d.note(x + 70, 395, day, size=12, anchor="middle", color="#0F172A", weight="bold")
    d.box("axis", 280, 372, 690, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.box("err", 290, 80, 680, 50, "Errors go up at any stage? Flip the flag off: every user is back on the old checkout in seconds, no rollback deploy.", **c(WARN))
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("bff-composition", "Backend for frontend: one tailored API per client", 1000, 470,
                "Each client gets a thin backend that calls the services it needs, in parallel, and shapes the response for that screen.")
    d.node("mob", "mobile", 50, 120, "Mobile app")
    d.node("web", "browser", 50, 280, "Web app")
    d.node("bm", "gateway", 270, 120, "Mobile BFF\n(small payloads)")
    d.node("bw", "gateway", 270, 280, "Web BFF\n(rich pages)")
    svcs = [("u", "Users", "user", 90), ("o", "Orders", "orders", 200), ("r", "Reviews", "server", 310)]
    for k, name, icon, y in svcs:
        d.node(k, icon, 560, y, f"{name} service", size=48)
        d.edge("bm", k, color=BLUE)
        d.edge("bw", k, color=PURPLE)
    d.edge("mob", "bm", color=GREY)
    d.edge("web", "bw", color=GREY)
    d.box("why", 700, 80, 270, 300, "What a BFF does\n• calls services in parallel\n  (API composition)\n• drops fields the screen\n  doesn't need\n• translates formats\n• handles client-specific auth\n  and versioning\n\nKeep it thin: no business\nrules, those stay in the\nservices.", **INFO)
    d.box("k", 30, 395, 940, 55, "Ben's order screen on mobile: one call to the Mobile BFF, which fetches the user, his last orders and their review status at the same time\nand returns 2 KB instead of three 20 KB responses.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("cqrs", "CQRS: separate models for writing and reading", 1000, 470,
                "Commands change state through the write model. Queries read from views built for them, updated by events.")
    d.node("u", "users", 40, 200, "Clients")
    d.box("cmd", 170, 105, 170, 60, "Commands\nPlaceOrder, CancelOrder", **c(BADBOX))
    d.box("qry", 170, 285, 170, 60, "Queries\nMyOrders, SalesByDay", **c(BLUEBOX))
    d.box("wm", 400, 95, 180, 80, "Write model\nvalidates rules,\nnormalized tables", **c(STEP))
    d.node("wdb", "db", 640, 105, "Postgres\n(source of truth)", size=48)
    d.node("bus", "topic", 640, 225, "events\nOrderPlaced", size=44)
    d.node("r1", "cache", 820, 120, "Redis: \"my orders\"\nper user", size=44)
    d.node("r2", "analytics", 820, 250, "Warehouse:\nsales by day", size=44)
    d.node("r3", "registry", 820, 365, "Search index", size=44)
    d.box("rm", 400, 275, 180, 80, "Read side\nsimple lookups on\npre-built views", **c(STEP))
    d.edge("u", "cmd", color=BAD)
    d.edge("u", "qry", color=BLUE)
    d.edge("cmd", "wm", color=BAD)
    d.edge("wm", "wdb", color=BAD)
    d.edge("wdb", "bus", "outbox / CDC", color=PURPLE)
    d.edge("bus", "r1", color=PURPLE)
    d.edge("bus", "r2", color=PURPLE)
    d.edge("bus", "r3", color=PURPLE)
    d.edge("qry", "rm", color=BLUE)
    d.edge("rm", "r3", "reads views", color=BLUE, dashed=True, points=[(490, 387)])
    d.box("k", 30, 405, 720, 50, "Each side scales and is shaped for its own job. The cost: read views lag the write side by a moment (eventual consistency).", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("event-sourcing", "Event sourcing: store what happened, derive the state", 1000, 470,
                "Instead of overwriting Ben's balance, append every change as an event. Today's balance is the events added up.")
    events = [("1", "AccountOpened", "balance 0"), ("2", "Deposited ₹5,000", "5,000"), ("3", "Withdrew ₹1,200", "3,800"),
              ("4", "Deposited ₹800", "4,600"), ("5", "Withdrew ₹600", "4,000")]
    d.note(30, 98, "Event store (append-only, never updated)", size=12, color="#0F172A", weight="bold")
    for i, (n, ev, bal) in enumerate(events):
        x = 30 + i * 190
        d.box(f"e{i}", x, 110, 170, 60, f"#{n}  {ev}", **c(PURPBOX))
        d.note(x + 85, 192, f"→ {bal}", size=12, anchor="middle", color=GREY)
        if i:
            d.edge(f"e{i - 1}", f"e{i}", color=PURPLE)
    d.box("state", 30, 230, 290, 90, "Current state (rebuilt by replay)\nBen's account: ₹4,000\nOr load a snapshot at #4 and\napply just #5.", **OKBOX)
    d.box("proj", 355, 230, 290, 90, "Projections (read models)\nmonthly statement, fraud\nfeatures, balance cache: each\nbuilt by reading the same events", **BLUEBOX)
    d.box("time", 680, 230, 290, 90, "Time travel and audit\n\"What was the balance on\n3 March?\" Replay up to that\nevent. Nothing is ever lost.", **INFO)
    d.box("cost", 30, 345, 940, 100, "The costs\n• Events are permanent, so changing their shape needs versioning (upcasting old events).\n• Replays get slow without snapshots; queries need projections, which are eventually consistent.\n• Deleting personal data (GDPR) needs care: store personal fields encrypted and throw away the key (crypto-shredding).", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("service-mesh", "A service mesh: a sidecar proxy beside every service", 1000, 480,
                "Services talk only to their local proxy. Proxies handle mTLS, retries, timeouts and metrics; a control plane configures them all.")
    d.group("cp", "net", 300, 70, 400, 90, "Control plane (Istio istiod, Linkerd)")
    d.box("cpb", 320, 102, 360, 44, "routing rules · certificates · policies", **c(PURPBOX))
    pods = [("a", 30, "Orders"), ("b", 355, "Payments"), ("c", 680, "Inventory")]
    for k, x, name in pods:
        d.group("p" + k, "panel", x, 195, 290, 150, f"Pod: {name}")
        d.node(k + "app", "server", x + 40, 240, f"{name} app", size=44)
        d.node(k + "sc", "sidecar", x + 190, 240, "Envoy sidecar", size=44)
        d.edge(k + "app", k + "sc", "localhost", color=GREY)
        anchor(d, k + "t", x + 212, 195)
        d.edge("cpb", k + "t", color=PURPLE, dashed=True)
    d.edge("asc", "bsc", "mTLS", color=GOOD, points=[(242, 375), (557, 375)])
    d.edge("bsc", "csc", "mTLS", color=GOOD, points=[(587, 375), (892, 375)])
    d.box("k1", 30, 405, 455, 55, "Every service gets encryption, retries, timeouts, circuit\nbreaking and tracing without changing its code.", **OKBOX)
    d.box("k2", 515, 405, 455, 55, "Cost: an extra hop and memory per pod, and a complex\nsystem to run. Worth it with many services and teams.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("strangler-fig", "The strangler fig: replace a legacy system piece by piece", 1000, 480,
                "A routing layer sits in front. Each feature moves to the new system in turn, until the old one handles nothing.")
    stages = [("Stage 1: put a facade in front", 0, 100), ("Stage 2: move features one by one", 60, 40),
              ("Stage 3: retire the legacy system", 100, 0)]
    for i, (title, new, old) in enumerate(stages):
        x = 30 + i * 325
        d.group(f"s{i}", "panel", x, 75, 290, 290, title)
        d.node(f"u{i}", "users", x + 117, 105, "users", size=44)
        d.node(f"p{i}", "proxy", x + 117, 195, "routing facade", size=44)
        d.edge(f"u{i}", f"p{i}", color=GREY)
        if old:
            d.node(f"o{i}", "server-down" if not new else "server", x + 30, 285, f"legacy\n{old}% of traffic", size=40)
            d.edge(f"p{i}", f"o{i}", color=HOT)
        if new:
            d.node(f"n{i}", "app", x + 210, 285, f"new service(s)\n{new}% of traffic", size=40)
            d.edge(f"p{i}", f"n{i}", color=GOOD)
    d.box("k", 30, 385, 940, 70, "Every step is small and reversible: if the new /orders endpoint misbehaves, route /orders back to the legacy system.\nNever a risky big-bang rewrite. Named after a fig that grows around a host tree until it stands on its own.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("serverless-flow", "A serverless photo pipeline: no servers to manage", 1000, 450,
                "Each step is a function that runs only when an event arrives, scales with traffic, and costs nothing when idle.")
    d.node("u", "mobile", 40, 150, "Anna uploads\na photo")
    d.node("api", "gateway", 190, 150, "API gateway")
    d.node("f1", "function", 340, 150, "fn: get upload URL")
    d.node("b", "bucket", 490, 150, "object storage\nraw/")
    d.node("f2", "function", 640, 150, "fn: make thumbnails\n(×1,000 in parallel)")
    d.node("b2", "bucket", 800, 70, "thumbs/")
    d.node("db", "db", 800, 200, "serverless DB\n(DynamoDB)")
    d.edge("u", "api", color=GREY)
    d.edge("api", "f1", color=GREY)
    d.edge("u", "b", "upload direct (pre-signed URL)", color=BLUE, dashed=True, points=[(68, 100), (518, 100)])
    d.edge("b", "f2", "upload event", color=HOT)
    d.edge("f2", "b2", color=GOOD)
    d.edge("f2", "db", color=GOOD)
    d.box("k1", 30, 310, 300, 115, "Good for\nspiky or event-driven work, glue\nbetween services, scheduled jobs,\nsmall APIs, small teams.", **OKBOX)
    d.box("k2", 350, 310, 300, 115, "Watch out for\ncold starts (100 ms to seconds),\ntime limits (15 min on Lambda),\nno local state, harder debugging.", **WARN)
    d.box("k3", 670, 310, 300, 115, "Cost\npay per request and per ms.\nCheap when idle or spiky; a busy,\nsteady service is often cheaper\non containers.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("tenancy-models", "Three ways to host many customers (tenants)", 1000, 470,
                "Silo gives each tenant its own copy; pool shares everything; bridge mixes them, tier by tier.")
    d.group("s", "panel", 30, 75, 290, 250, "Silo: one stack per tenant")
    for i, t in enumerate(["Acme", "Globex", "Initech"]):
        y = 110 + i * 70
        d.node(f"sa{i}", "server", 60, y, "", size=36)
        d.node(f"sd{i}", "db", 140, y, "", size=36)
        d.note(200, y + 22, t, size=12, color="#0F172A", weight="bold")
    d.group("p", "panel", 355, 75, 290, 250, "Pool: everything shared")
    d.node("pa", "app", 400, 120, "shared app\nservers", size=44)
    d.node("pd", "db", 540, 120, "shared DB\ntenant_id column", size=44)
    d.box("pt", 380, 230, 240, 70, "every query filtered by\ntenant_id (or row-level\nsecurity)", **c(CODE))
    d.group("b", "panel", 680, 75, 290, 250, "Bridge: shared app, split data")
    d.node("ba", "app", 795, 110, "shared app servers", size=44)
    for i, t in enumerate(["schema acme", "schema globex", "big tenant: own DB"]):
        d.box(f"bd{i}", 700, 200 + i * 40, 250, 32, t, **c(PURPBOX if i < 2 else OKBOX))
    d.box("k1", 30, 345, 290, 105, "Strongest isolation, easy per-\ntenant backup and compliance.\nMost expensive; hard to operate\nhundreds of copies.", **c(OKBOX))
    d.box("k2", 355, 345, 290, 105, "Cheapest and simplest to run.\nRisks: a noisy neighbour, and\none missing WHERE leaks data\nbetween tenants.", **c(WARN))
    d.box("k3", 680, 345, 290, 105, "The common SaaS answer: pool\nmost tenants, silo the big or\nregulated ones (\"enterprise\ntier\").", **c(BLUEBOX))
    d.write(OUT)
