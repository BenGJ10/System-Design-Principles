"""Beginner 'fundamentals' diagrams for Introduction/ (chapter 1). Built from introduction.py."""
from gen import Diagram

HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
BLUE = "#2563EB"
PURPLE = "#7C3AED"
INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=12)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=12)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=12)
BLUEBOX = dict(fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, align="left", size=12)
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=11)


def build(OUT):
    # ---------------------------------------------------------------- lesson 0
    d = Diagram("client-server", "The client–server model", 1000, 470,
                "A client asks, a server answers. Almost everything on the web is this conversation, repeated billions of times.")
    d.node("laptop", "browser", 60, 120, "Client: web browser")
    d.node("phone", "mobile", 60, 290, "Client: mobile app")
    d.node("net", "internet", 330, 200, "The internet")
    d.node("srv", "server", 600, 200, "Server\n(a computer that\nnever sleeps)", size=64)
    d.node("db", "db", 860, 200, "Database")
    d.edge("laptop", "net", "request", color=BLUE)
    d.edge("phone", "net", "request", color=BLUE)
    d.edge("net", "srv", "GET /products/42", color=BLUE, points=[(470, 200)])
    d.edge("srv", "net", "200 OK + data", color=GOOD, points=[(470, 290)])
    d.edge("srv", "db", "read / write", both=True)
    d.box("req", 250, 380, 330, 70, "GET /products/42 HTTP/1.1\nHost: shop.example.com", **CODE)
    d.box("res", 600, 380, 370, 70, 'HTTP/1.1 200 OK\n{"id": 42, "name": "Keyboard", "price": 1200}', **CODE)
    d.write(OUT)

    d = Diagram("three-tier-app", "Frontend, backend and database: the three layers of most apps", 1000, 430,
                "Each layer has one job. Keeping them separate is what later lets you scale each one on its own.")
    d.group("fe", "panel", 30, 75, 290, 320, "1. Frontend (presentation)")
    d.node("b", "browser", 70, 120, "Website\n(HTML, CSS, JS)")
    d.node("m", "mobile", 220, 120, "Mobile app\n(iOS, Android)")
    d.box("fe_t", 50, 250, 250, 120, "What the user sees and taps.\nRuns on the user's device.\nAsks the backend for data.", **BLUEBOX)
    d.group("be", "panel", 355, 75, 290, 320, "2. Backend (application)")
    d.node("api", "app", 468, 120, "API server\n(Java, Python, Node, Go…)")
    d.box("be_t", 375, 250, 250, 120, "Business rules: \"is this\ncoupon valid?\", \"can this user\nsee that order?\" Runs on\nyour servers.", **WARN)
    d.group("da", "panel", 680, 75, 290, 320, "3. Data")
    d.node("db", "db", 793, 120, "Database\n(PostgreSQL, MySQL…)")
    d.box("da_t", 700, 250, 250, 120, "Remembers everything:\nusers, orders, products.\nSurvives restarts.", **OKBOX)
    d.edge("m", "api", "HTTP / JSON")
    d.edge("b", "api", points=[(98, 228), (496, 228)])
    d.edge("api", "db", "SQL queries")
    d.write(OUT)

    d = Diagram("single-server-app", "Version 1 of almost every product: one server", 1000, 420,
                "Web server, application code and database all on one machine. Cheap and simple, and the starting point for every later lesson.")
    d.node("users", "users", 60, 190, "A few hundred users")
    d.group("box", "panel", 260, 80, 480, 300, "One server (e.g. a small cloud VM: 2 CPU cores, 4 GB RAM)")
    d.node("web", "proxy", 300, 190, "Web server\n(Nginx)")
    d.node("app", "app", 470, 190, "Your app\n(code)")
    d.node("db", "db", 640, 190, "Database")
    d.edge("users", "web", "HTTPS")
    d.edge("web", "app")
    d.edge("app", "db")
    d.box("pro", 770, 90, 210, 120, "Good\n• simple to build\n• cheap\n• easy to debug", **OKBOX)
    d.box("con", 770, 230, 210, 140, "Breaks when…\n• traffic grows (too slow)\n• the machine dies\n  (everything is down)\n• you deploy (downtime)", **BADBOX)
    d.write(OUT)

    d = Diagram("inside-a-server", "What is inside a server?", 1000, 420,
                "A server is just a computer. Its four resources decide how much work it can do, and one of them always runs out first.")
    d.group("srv", "panel", 30, 75, 940, 310, "One server, e.g. 8 cores · 32 GB RAM · 1 TB SSD · 10 Gbps network")
    items = [("cpu", "cpu", 70, "CPU (cores)", "Does the actual work:\nrunning your code.\nMore cores = more\nwork at the same time.", "Runs out with: heavy\ncomputation, encryption,\nimage processing"),
             ("ram", "cache", 300, "RAM (memory)", "Very fast, temporary\nstorage. Lost when\npower goes off.", "Runs out with: big caches,\nmany connections,\nlarge data in memory"),
             ("disk", "disk", 530, "Disk / SSD", "Slower, permanent\nstorage: files and\ndatabase data.", "Runs out with: logs,\nuploads, growing\ndatabase tables"),
             ("nic", "router", 760, "Network", "Sends and receives\ndata to/from other\nmachines.", "Runs out with: video,\nlarge downloads,\nchatty services")]
    for nid, icon, x, title, what, limit in items:
        d.node(nid, icon, x + 72, 115, title)
        d.box(nid + "_w", x, 200, 200, 80, what, fill="#FFFFFF", stroke="#CBD5E1", size=11)
        d.box(nid + "_l", x, 290, 200, 70, limit, fill="#FFFBEB", stroke="#FCD34D", color="#78350F", size=11)
    d.write(OUT)

    d = Diagram("request-lifecycle", "What happens when you tap \"View product\"", 1000, 430,
                "Seven small steps. Every later topic (DNS, load balancers, caches, databases) speeds up or protects one of them.")
    steps = ["1. You tap\nthe button", "2. App finds the\nserver's address\n(DNS)", "3. Request travels\nover the internet", "4. Server runs\nyour code",
             "5. Code asks the\ndatabase", "6. Server sends\nthe response", "7. App shows\nthe product"]
    xs = [40, 300, 560, 820, 820, 560, 300]
    ys = [100, 100, 100, 100, 270, 270, 270]
    for i, (s, x, y) in enumerate(zip(steps, xs, ys)):
        d.box(f"s{i}", x, y, 160, 80, s, **STEP)
        if i:
            d.edge(f"s{i - 1}", f"s{i}", color=BLUE)
    d.box("t", 40, 270, 200, 120, "Typical total:\n100–500 ms.\nGoal of system design:\nkeep it fast and working\nfor millions of users.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 1
    d = Diagram("requirements-to-design", "Requirements decide the design", 1000, 470,
                "Functional requirements say WHAT to build. Non-functional requirements say HOW WELL, and they drive most design decisions.")
    d.box("fr", 30, 90, 300, 160, "Functional (what it does)\n• shorten a long URL\n• redirect to the long URL\n• custom alias (optional)\n• links expire (optional)", **BLUEBOX)
    d.box("nfr", 30, 270, 300, 160, "Non-functional (how well)\n• 100M new links / month\n• redirect in < 50 ms\n• 99.99% available\n• links never collide", **WARN)
    d.box("d1", 470, 90, 500, 50, "→ an API: POST /urls, GET /{code}", fill="#FFFFFF", stroke="#93C5FD", color="#1E3A8A", align="left")
    d.box("d2", 470, 160, 500, 50, "→ a table: code → long URL, owner, expiry", fill="#FFFFFF", stroke="#93C5FD", color="#1E3A8A", align="left")
    d.box("d3", 470, 255, 500, 50, "→ read-heavy, so add a cache in front of the database", fill="#FFFFFF", stroke="#FCD34D", color="#78350F", align="left")
    d.box("d4", 470, 320, 500, 50, "→ 99.99%: no single point of failure, replicas", fill="#FFFFFF", stroke="#FCD34D", color="#78350F", align="left")
    d.box("d5", 470, 385, 500, 50, "→ unique ID generator, not random guesses", fill="#FFFFFF", stroke="#FCD34D", color="#78350F", align="left")
    d.edge("fr", "d1", color=BLUE)
    d.edge("fr", "d2", color=BLUE)
    d.edge("nfr", "d3", color=HOT)
    d.edge("nfr", "d4", color=HOT)
    d.edge("nfr", "d5", color=HOT)
    d.write(OUT)

    d = Diagram("hld-vs-lld", "High-level design vs low-level design", 1000, 450,
                "Same product, two zoom levels. HLD: which boxes and how they connect. LLD: what's inside one box.")
    d.group("h", "panel", 30, 75, 455, 340, "HLD: the whole system (boxes + arrows)")
    d.node("u", "users", 60, 200, "Users")
    d.node("lb", "lb", 180, 200, "Load\nbalancer")
    d.node("svc", "app", 300, 130, "Parking\nservice")
    d.node("pay", "payment", 300, 280, "Payment\nservice")
    d.node("db", "db", 410, 200, "DB", size=48)
    d.edge("u", "lb")
    d.edge("lb", "svc")
    d.edge("lb", "pay")
    d.edge("svc", "db")
    d.group("l", "panel", 515, 75, 455, 340, "LLD: inside the parking service (classes)")
    d.box("pl", 640, 105, 200, 70, "ParkingLot\n+ park(vehicle): Ticket\n+ leave(ticket): Fee", fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=10)
    d.box("fl", 540, 225, 180, 64, "Floor\n+ findFreeSpot(type)", fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=10)
    d.box("sp", 760, 225, 190, 64, "<<interface>>\nPricingStrategy", fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=10)
    d.box("sp2", 540, 330, 180, 56, "Spot\n- size, isFree", fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=10)
    d.box("hp", 760, 330, 190, 56, "HourlyPricing", fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=10)
    d.edge("pl", "fl", "has many", color=PURPLE)
    d.edge("pl", "sp", "uses", color=PURPLE)
    d.edge("fl", "sp2", "has many", color=PURPLE)
    d.edge("hp", "sp", "implements", dashed=True, color=PURPLE)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("function-vs-network-call", "A function call vs a network call", 1000, 430,
                "Splitting a monolith into services turns cheap, reliable function calls into slow, unreliable network calls.")
    d.group("m", "panel", 30, 75, 455, 320, "Inside a monolith: one program")
    d.box("o1", 60, 120, 160, 60, "Order module", **STEP)
    d.box("p1", 300, 120, 160, 60, "Payment module", **STEP)
    d.edge("o1", "p1", "charge(order)", color=GOOD)
    d.box("mt", 60, 230, 400, 140, "Function call\n• takes nanoseconds\n• always arrives\n• one transaction can cover both modules\n• one deploy, one log file", **OKBOX)
    d.group("s", "panel", 515, 75, 455, 320, "Microservices: two programs on two machines")
    d.node("o2", "orders", 545, 120, "Order service")
    d.node("net", "internet", 735, 124, "Network", size=48)
    d.node("p2", "payment", 885, 120, "Payment service")
    d.edge("o2", "net", "POST /charges", color=HOT)
    d.edge("net", "p2", color=HOT)
    d.box("st", 545, 230, 400, 140, "Network call\n• takes milliseconds\n• can be lost, slow or time out\n• no shared transaction: needs retries,\n  idempotency, sagas", **BADBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("server-under-load", "What \"too much load\" looks like", 1000, 440,
                "A server can only work on so many requests at once. Extra requests wait in a queue, and waiting is what users feel as slowness.")
    d.node("in", "users", 40, 190, "1,000 requests\nper second arrive")
    d.group("q", "panel", 200, 150, 300, 110, "Waiting queue (grows and grows)")
    for i in range(6):
        d.box(f"r{i}", 215 + i * 47, 185, 38, 50, "req", fill="#FDF2F8", stroke="#F9A8D4", color="#9D174D", size=10)
    d.group("srv", "panel", 560, 75, 220, 300, "Server: 8 workers busy")
    for i in range(4):
        d.node(f"w{i}", "cpu", 590 + (i % 2) * 100, 110 + (i // 2) * 110, "busy", size=44)
    d.box("cap", 575, 330, 190, 34, "can finish ~600 req/s", fill="#FFFFFF", stroke="#CBD5E1", size=11)
    d.edge("in", "q", color=HOT)
    d.edge("q", "srv", color=HOT)
    d.box("eff", 810, 120, 170, 210, "Effects\n• wait time grows\n• timeouts\n• errors (503)\n• memory fills\n• server crashes\n\nFix: a bigger\nserver, or more\nservers", **BADBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("spof-vs-redundancy", "A single point of failure vs redundancy", 1000, 440,
                "If one broken part takes everything down, that part is a single point of failure. The fix is a spare that takes over.")
    d.group("a", "secure", 30, 75, 455, 330, "One server: it dies, the site is down")
    d.node("u1", "users", 60, 180, "Users")
    d.node("s1", "server-down", 330, 180, "The only server\n(crashed)")
    d.edge("u1", "s1", "❌ errors", color=BAD, dashed=True)
    d.box("a_t", 60, 320, 400, 60, "Downtime lasts until someone fixes it\n(minutes to hours)", **BADBOX)
    d.group("b", "panel", 515, 75, 455, 330, "Two servers + load balancer: users don't notice")
    d.node("u2", "users", 545, 180, "Users")
    d.node("lb", "lb", 680, 180, "Load balancer")
    d.node("ok", "server", 860, 100, "Server A ✓")
    d.node("dn", "server-down", 860, 215, "Server B ✗")
    d.edge("u2", "lb")
    d.edge("lb", "ok", "all traffic", color=GOOD)
    d.edge("lb", "dn", dashed=True, color=BAD)
    d.box("b_t", 545, 325, 400, 60, "Health checks notice B is down and stop\nsending it traffic within seconds", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("why-timeouts", "Why every network call needs a timeout", 1000, 470,
                "A slow dependency is often worse than a dead one: without timeouts, it quietly uses up all your workers.")
    d.group("a", "secure", 30, 75, 455, 360, "No timeout: one slow service takes you down")
    d.node("app1", "app", 70, 180, "Your app\n(100 workers)")
    d.node("pay1", "payment", 330, 180, "Payment provider\n(responding in 60 s)")
    d.edge("app1", "pay1", "every worker waits…", color=BAD, width=3)
    d.box("a_t", 50, 310, 415, 100, "After a few seconds all 100 workers are stuck\nwaiting. New users, even those just browsing,\nget no response. One slow service = full outage.", **BADBOX)
    d.group("b", "panel", 515, 75, 455, 360, "2 s timeout + fallback: fail fast, stay up")
    d.node("app2", "app", 555, 180, "Your app")
    d.node("pay2", "payment", 815, 180, "Payment provider\n(slow)")
    d.edge("app2", "pay2", "give up after 2 s", color=GOOD)
    d.box("b_t", 535, 310, 415, 100, "Workers are freed after 2 s. Checkout shows\n\"payment delayed, we'll confirm by email\";\nbrowsing keeps working. Retry later (safely).", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("stale-read-story", "Why you sometimes see old data: a two-copy story", 1000, 470,
                "Ben changes his profile photo. His friend Pavan reads from a different copy of the database a moment later.")
    d.node("ben", "user", 40, 110, "Ben (Mumbai)")
    d.node("p", "db", 330, 110, "Main copy\n(primary)")
    d.node("r", "db-replica", 650, 110, "Second copy\n(replica, Singapore)")
    d.node("pavan", "user", 900, 110, "Pavan")
    d.edge("ben", "p", "① new photo", color=BLUE)
    d.edge("p", "r", "③ copy arrives\n(after ~1 s)", dashed=True, color=PURPLE)
    d.edge("pavan", "r", "② reads", color=HOT)
    d.box("t0", 40, 280, 290, 150, "t = 0 ms\nBen saves the new photo.\nThe primary has it.", **BLUEBOX)
    d.box("t1", 355, 280, 290, 150, "t = 200 ms\nPavan opens Ben's profile. His read\ngoes to the replica, which still has\nthe OLD photo. Pavan sees stale data.", **WARN)
    d.box("t2", 670, 280, 290, 150, "t = 1,000 ms\nThe change reaches the replica.\nNow everyone sees the new photo.\nThis is eventual consistency.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("network-partition", "A network partition: the cable between the copies is cut", 1000, 500,
                "Both data centres are running, but they can't talk to each other. Each side must decide what to do with requests.")
    d.group("l", "panel", 30, 75, 360, 240, "Data centre A (Mumbai)")
    d.node("ua", "users", 70, 150, "Users in India")
    d.node("da", "db", 270, 150, "Copy A")
    d.group("r", "panel", 610, 75, 360, 240, "Data centre B (Singapore)")
    d.node("db", "db", 660, 150, "Copy B")
    d.node("ub", "users", 860, 150, "Users in Asia")
    d.edge("ua", "da")
    d.edge("ub", "db")
    d.edge("da", "db", "✂ link down: copies can't sync", color=BAD, dashed=True, both=True)
    d.box("cp", 30, 345, 455, 120, "Choice 1: stay CONSISTENT (CP)\nRefuse writes (or reads) on the side that might be\nout of date. Some users see errors, but nobody\nsees wrong data. Example: a bank balance.", **BLUEBOX)
    d.box("ap", 515, 345, 455, 120, "Choice 2: stay AVAILABLE (AP)\nBoth sides keep accepting requests. Everyone gets\nan answer, but the copies may disagree and must be\nmerged later. Example: a like count, a cart.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("program-process-thread", "Program, process, thread and core", 1000, 450,
                "A program is code on disk. Running it creates a process. A process has threads. Threads run on CPU cores.")
    d.box("prog", 30, 180, 150, 80, "Program\nbookshop.jar\n(code on disk)", **INFO)
    d.group("proc", "panel", 230, 75, 400, 330, "Process (the running program: own memory)")
    d.box("mem", 250, 110, 360, 60, "Shared memory: cache, variables, connection pool", fill="#F5F3FF", stroke="#C4B5FD", color="#5B21B6", size=11)
    for i in range(3):
        d.box(f"t{i}", 250 + i * 125, 200, 110, 80, f"Thread {i + 1}\nhandles one\nrequest", **STEP)
    d.box("note", 250, 310, 360, 70, "Threads share the memory, which is fast,\nbut it's also how race conditions happen.", **WARN)
    d.group("cpu", "panel", 680, 75, 290, 330, "CPU with 4 cores")
    for i in range(4):
        d.node(f"c{i}", "cpu", 715 + (i % 2) * 130, 115 + (i // 2) * 130, f"Core {i + 1}", size=48)
    d.edge("prog", "proc", "run")
    d.edge("proc", "cpu", "scheduled onto")
    d.write(OUT)

    d = Diagram("race-condition-counter", "A race condition: two threads, one counter", 1000, 420,
                "Both threads read the same old value before either writes. One update is lost.")
    d.box("h1", 40, 80, 200, 40, "Thread A", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box("h2", 760, 80, 200, 40, "Thread B", fill="#ECFEFF", stroke="#67E8F9", color="#155E75", header=True)
    d.box("v", 400, 80, 200, 40, "likes = 10", fill="#FFFFFF", stroke="#94A3B8", header=True)
    rows = [("read likes → 10", "", "10"), ("", "read likes → 10", "10"), ("write 10 + 1 = 11", "", "11"), ("", "write 10 + 1 = 11", "11 ❌ (should be 12)")]
    for i, (a, b, v) in enumerate(rows):
        y = 140 + i * 60
        if a:
            d.box(f"a{i}", 40, y, 200, 44, a, fill="#FFFFFF", stroke="#818CF8", color="#3730A3", size=12)
        if b:
            d.box(f"b{i}", 760, y, 200, 44, b, fill="#FFFFFF", stroke="#67E8F9", color="#155E75", size=12)
        d.box(f"v{i}", 400, y, 200, 44, v, fill="#FEF2F2" if "❌" in v else "#F8FAFC", stroke="#FCA5A5" if "❌" in v else "#CBD5E1",
              color="#991B1B" if "❌" in v else "#334155", size=12, header="❌" in v)
    d.note(500, 400, "Fix: make read-and-update one atomic step (UPDATE posts SET likes = likes + 1), or use a lock.",
           anchor="middle", color="#166534", weight="bold")
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("latency-throughput-road", "Latency, throughput and bandwidth: a highway", 1000, 400,
                "Three different questions about the same road, and the same three questions apply to a network or a server.")
    d.box("a", 30, 150, 120, 60, "City A", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box("b", 850, 150, 120, 60, "City B", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box("road", 200, 140, 600, 80, "🚗 🚗 🚗   🚗 🚗   🚗 🚗 🚗   🚗\n🚗   🚗 🚗 🚗   🚗 🚗   🚗 🚗 🚗", fill="#F1F5F9", stroke="#94A3B8", size=14)
    d.edge("a", "road")
    d.edge("road", "b")
    d.box("lat", 30, 260, 300, 110, "Latency\nHow long ONE car takes from A to B.\n30 minutes.\n(One request: 120 ms)", **BLUEBOX)
    d.box("thr", 350, 260, 300, 110, "Throughput\nHow many cars arrive per hour.\n2,000 cars/hour.\n(Server: 5,000 requests/s)", **OKBOX)
    d.box("bw", 670, 260, 300, 110, "Bandwidth\nHow many lanes the road has: the\nmaximum possible throughput.\n(Network link: 1 Gbps)", **WARN)
    d.write(OUT)

    d = Diagram("where-time-goes", "Where the time goes in one 300 ms page load", 1000, 330,
                "Each bar's width is its share of the total. To make it faster, attack the widest bars first.")
    parts = [("DNS\n20 ms", 20, "#93C5FD"), ("TCP\n40 ms", 40, "#A5B4FC"), ("TLS\n40 ms", 40, "#C4B5FD"), ("Server code\n60 ms", 60, "#FDBA74"),
             ("Database\n80 ms", 80, "#F9A8D4"), ("Download\n60 ms", 60, "#86EFAC")]
    x = 40
    scale = 920 / 300
    for i, (lab, ms, col) in enumerate(parts):
        w = ms * scale
        d.box(f"p{i}", x, 100, w - 4, 70, lab, fill=col, stroke="#FFFFFF", color="#0F172A", header=True, size=11)
        x += w
    d.box("f1", 40, 200, 300, 90, "Network setup (DNS+TCP+TLS)\n= 100 ms\nFix: reuse connections, CDN,\nservers closer to users", **BLUEBOX)
    d.box("f2", 360, 200, 300, 90, "Database = 80 ms\nFix: an index, a cache,\nfewer queries per page", **WARN)
    d.box("f3", 680, 200, 280, 90, "Download = 60 ms\nFix: compress, send less,\nserve images from a CDN", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("retry-double-charge", "The retry problem, and how an idempotency key fixes it", 1000, 520,
                "The network lost the response, not the request. A blind retry charges twice; a retry with the same key is harmless.")

    def lanes(prefix, x0, title, kind, rows, result, style):
        d.group(prefix, kind, x0, 75, 455, 420, title)
        ax, bx = x0 + 70, x0 + 385
        d.box(prefix + "A", ax - 50, 105, 100, 36, "App", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
        d.box(prefix + "B", bx - 60, 105, 120, 36, "Payment API", fill="#ECFDF5", stroke="#6EE7B7", color="#065F46", header=True)
        d.box(prefix + "Ae", ax - 1, 350, 2, 2, "", fill="#94A3B8", stroke="#94A3B8")
        d.box(prefix + "Be", bx - 1, 350, 2, 2, "", fill="#94A3B8", stroke="#94A3B8")
        d.edge(prefix + "A", prefix + "Ae", arrow=False, dashed=True, color="#CBD5E1")
        d.edge(prefix + "B", prefix + "Be", arrow=False, dashed=True, color="#CBD5E1")
        for k, (label, frm, to, color, dashed, y) in enumerate(rows):
            fx = ax if frm == "A" else bx
            tx = ax if to == "A" else (bx if to == "B" else ax + 95)
            d.box(f"{prefix}f{k}", fx - 1, y - 1, 2, 2, "", fill=color, stroke=color)
            if to == "X":
                d.box(f"{prefix}t{k}", tx - 40, y - 13, 80, 26, "✕ lost", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=11)
            else:
                d.box(f"{prefix}t{k}", tx - 1, y - 1, 2, 2, "", fill=color, stroke=color)
            d.edge(f"{prefix}f{k}", f"{prefix}t{k}", label, color=color, dashed=dashed)
        d.box(prefix + "r", x0 + 20, 375, 415, 100, result, **style)

    lanes("a", 30, "Without idempotency: charged twice", "secure",
          [("① charge ₹500", "A", "B", BLUE, False, 175), ("② charged ✓ → reply", "B", "X", GOOD, True, 225),
           ("③ timed out, so retry: charge ₹500", "A", "B", BLUE, False, 275), ("④ charged AGAIN", "B", "A", BAD, False, 325)],
          "The server can't tell a retry from a new payment.\nResult: ₹1,000 charged.", BADBOX)
    lanes("b", 515, "With an idempotency key: charged once", "panel",
          [("① charge ₹500, key=K7", "A", "B", BLUE, False, 175), ("② charged ✓ → reply", "B", "X", GOOD, True, 225),
           ("③ retry: charge ₹500, key=K7", "A", "B", BLUE, False, 275), ("④ \"already did K7\" → same reply", "B", "A", GOOD, False, 325)],
          "The server remembers K7 and returns the saved\nresult without charging again.\nResult: ₹500 charged.", OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("estimation-flow", "From users to servers and storage: the estimation chain", 1000, 470,
                "Start from something you can guess (users and what they do), then multiply and divide your way to the numbers that decide the design.")
    chain = [("dau", "Daily active users\n10 million"), ("act", "× actions per user\n× 20 per day"), ("day", "= requests per day\n200 million"),
             ("qps", "÷ 86,400 s\n≈ 2,300 per second"), ("peak", "× 3 for peaks\n≈ 7,000 per second")]
    for i, (cid, txt) in enumerate(chain):
        d.box(cid, 30 + i * 194, 100, 170, 70, txt, **STEP)
        if i:
            d.edge(chain[i - 1][0], cid, color=BLUE)
    d.box("srv", 600, 230, 370, 70, "÷ ~1,000 requests/s per server\n≈ 7 servers (+ spares = ~10)", **OKBOX)
    d.box("sto", 30, 230, 520, 70, "Storage: 1 million new posts/day × 1 KB\n= 1 GB/day ≈ 365 GB/year", **BLUEBOX)
    d.edge("peak", "srv", color=GOOD)
    d.edge("day", "sto", color=BLUE)
    d.box("so", 30, 340, 940, 100, "So what?\n• ~7,000 req/s at peak: a handful of app servers behind a load balancer is plenty.\n• 365 GB/year: one database (with a replica) holds years of data, so no sharding needed yet.\nThe numbers decide what you build, and what you don't need to build.", **WARN)
    d.write(OUT)
