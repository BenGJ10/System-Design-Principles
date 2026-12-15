"""Diagrams for Reliability Patterns/ (chapter 8)."""
from gen import Diagram

CHAPTER_DIR = "Reliability Patterns"
HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
BLUE = "#2563EB"
GREY = "#545B64"
INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=12)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=12)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=12)
BLUEBOX = dict(fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, align="left", size=12)
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=12)
GREYBOX = dict(fill="#F1F5F9", stroke="#CBD5E1", color="#64748B", header=True, align="left", size=12, dashed=True)
FILL_OK = dict(fill="#86EFAC", stroke="#16A34A", color="#14532D", header=True, size=11)
FILL_BAD = dict(fill="#FCA5A5", stroke="#DC2626", color="#7F1D1D", header=True, size=11)
FILL_BLUE = dict(fill="#93C5FD", stroke="#2563EB", color="#1E3A8A", header=True, size=11)


def anchor(d, k, x, y, color="#94A3B8"):
    d.box(k, x - 1, y - 1, 2, 2, "", fill=color, stroke=color)


def _build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("retry-storm-vs-jitter", "Why retries need backoff and jitter", 1000, 500,
                "A service blips and 1,000 clients fail at once. If they all retry on the same schedule, they hit it together again and again.")
    x0, ps = 200, 88

    def X(t):
        return x0 + t * ps

    def bar(k, t, base, h, text, st, w=30):
        d.box(k, X(t) - w / 2, base - h, w, h, text, **st)
    for label, base in [("Fixed retry times\n(1 s, 2 s, 4 s)", 215), ("Exponential backoff\n+ random jitter", 385)]:
        d.note(30, base - 55, label, size=12, color="#0F172A", weight="bold")
        d.box("ax" + str(base), x0 - 20, base, 8 * ps + 40, 2, "", fill="#94A3B8", stroke="#94A3B8")
    bar("a0", 0, 215, 110, "", FILL_BLUE)
    for i, t in enumerate([1, 2, 4]):
        bar(f"a{i + 1}", t, 215, 110, "", FILL_BAD)
        d.note(X(t), 98, "1,000", size=11, color=BAD, anchor="middle", weight="bold")
    d.note(X(0), 98, "1,000", size=11, color=BLUE, anchor="middle", weight="bold")
    bar("b0", 0, 385, 110, "", FILL_BLUE)
    hs = [30, 48, 62, 55, 44, 58, 40, 34, 28, 32, 22, 18, 14, 11, 8]
    for i, h in enumerate(hs):
        bar(f"b{i + 1}", 0.6 + i * 0.5, 385, h, "", FILL_OK, w=26)
    for t in range(9):
        d.note(X(t), 405, f"{t} s", size=11, anchor="middle")
    d.box("k1", 30, 425, 455, 60, "Synchronised retries = a retry storm\nThe recovering service is hit by 1,000 at once, every time.", **BADBOX)
    d.box("k2", 515, 425, 455, 60, "Backoff + jitter spreads the load out\nThe service gets a gentle trickle it can actually handle.", **OKBOX)
    d.write(OUT)

    d = Diagram("deadline-budget", "Deadlines: pass the time that's left, not a fresh timeout", 1000, 440,
                "Ben's app will wait 1 second. Each service subtracts what it used and tells the next one how much time remains.")
    hops = [("app", "Ben's app", "will wait 1,000 ms", BLUEBOX), ("api", "API gateway", "used 150 ms", INFO),
            ("ord", "Orders service", "used 300 ms", INFO), ("inv", "Inventory service", "needs ~600 ms:\nnot enough time left,\nfails fast", WARN)]
    for i, (k, title, body, st) in enumerate(hops):
        d.box(k, 30 + i * 242, 125, 215, 110, f"{title}\n{body}", **st)
    d.edge("app", "api", color=BLUE)
    d.edge("api", "ord", color=BLUE)
    d.edge("ord", "inv", color=HOT)
    for i, (t, c) in enumerate([("1,000 ms left", BLUE), ("850 ms left", BLUE), ("550 ms left", HOT)]):
        d.note(30 + i * 242 + 228, 112, t, size=11, color=c, anchor="middle", weight="bold")
    d.box("bad", 30, 265, 455, 140, "Without deadlines\nEvery hop uses its own fixed timeout (say 2 s).\nThe app gives up after 1 s, but Orders and\nInventory keep working for another second or\ntwo on a request nobody is waiting for.", **BADBOX)
    d.box("ok", 515, 265, 455, 140, "With deadline propagation\nThe remaining time travels with the request\n(e.g. a header or gRPC deadline). Work that\ncan't finish in time stops early, freeing\ncapacity for requests that can.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("breaker-timeline", "A circuit breaker over time", 1000, 430,
                "Calls from the checkout service to a payment provider. When too many fail, the breaker opens and stops calling for a while.")
    seq = ["✓", "✓", "✗", "✓", "✗", "✗", "✗", "✗", "✗", "f", "f", "f", "f", "f", "?", "✓", "✓", "✓"]
    for i, c in enumerate(seq):
        x = 40 + i * 52
        if c == "✓":
            st = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=14)
        elif c == "✗":
            st = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=14)
        elif c == "f":
            st = dict(fill="#F1F5F9", stroke="#CBD5E1", color="#64748B", header=True, size=10)
            c = "fall-\nback"
        else:
            st = dict(fill="#FFFBEB", stroke="#F59E0B", color="#78350F", header=True, size=14)
            c = "✓"
        d.box(f"c{i}", x, 95, 44, 50, c, **st)
    bands = [(0, 8, "Closed: calls go through, failures are counted", "#DCFCE7", "#86EFAC", "#166534"),
             (9, 13, "Open: fail fast for 30 s", "#FEE2E2", "#FCA5A5", "#991B1B"),
             (14, 14, "trial", "#FEF3C7", "#F59E0B", "#78350F"),
             (15, 17, "Closed again", "#DCFCE7", "#86EFAC", "#166534")]
    for i, (a, b, text, fill, stroke, color) in enumerate(bands):
        d.box(f"band{i}", 40 + a * 52, 165, (b - a) * 52 + 44, 36, text, fill=fill, stroke=stroke, color=color, header=True, size=11)
    d.note(40 + 14 * 52 + 22, 225, "half-open", size=11, color="#78350F", anchor="middle")
    d.box("k1", 30, 255, 300, 145, "Trip\n5 failures in the last 10 calls\n(or > 50% failing) → open.\nNo more calls to a service\nthat is clearly struggling.", **BADBOX)
    d.box("k2", 350, 255, 300, 145, "Fail fast\nWhile open, callers get an\nimmediate error or a fallback\n(\"payment delayed, we'll\nconfirm by email\").", **INFO)
    d.box("k3", 670, 255, 300, 145, "Probe, then recover\nAfter 30 s, let one trial call\nthrough (half-open). Success\ncloses the breaker; failure\nopens it for another 30 s.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("shared-vs-separate-pools", "Bulkheads: one shared pool vs separate pools", 1000, 450,
                "Recommendations becomes very slow. With one shared pool, its requests take every thread; with bulkheads, only its own.")
    d.group("a", "secure", 30, 75, 455, 270, "One shared pool of 100 threads")
    d.box("a0", 50, 115, 415, 56, "All 100 threads stuck waiting on Recommendations", **dict(BADBOX, align="center"))
    for i, t in enumerate(["Checkout ✗  no free thread", "Search ✗  no free thread", "Recommendations ✗  slow"]):
        d.box(f"a{i + 1}", 50, 185 + i * 50, 415, 40, t, fill="#FFFFFF", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    d.group("b", "panel", 515, 75, 455, 270, "Separate pools (bulkheads)")
    rows = [("Checkout pool: 40 threads  ✓ working", OKBOX), ("Search pool: 30 threads  ✓ working", OKBOX),
            ("Recommendations pool: 30 threads, all stuck\n→ fail fast and hide the widget", BADBOX)]
    for i, (t, st) in enumerate(rows):
        d.box(f"b{i}", 535, 115 + i * 72, 415, 60, t, **dict(st, align="center"))
    d.box("k1", 30, 365, 455, 60, "One slow dependency takes down the whole service.", **BADBOX)
    d.box("k2", 515, 365, 455, 60, "The damage stays in one compartment, like a ship's\nwatertight bulkheads. Checkout keeps selling.", **OKBOX)
    d.write(OUT)

    d = Diagram("cell-architecture", "Cell-based architecture: limit the blast radius", 1000, 480,
                "Run several complete, independent copies of the system (cells), each serving a slice of customers.")
    d.node("r", "router-svc", 472, 85, "Cell router (by customer ID)")
    cells = [("c1", 30, "Cell 1: customers A–H", "panel", "app", "server"),
             ("c2", 355, "Cell 2: customers I–P", "panel", "app", "server"),
             ("c3", 680, "Cell 3: customers Q–Z", "secure", "bad", "server-down")]
    for k, x, title, kind, _, icon in cells:
        d.group(k, kind, x, 200, 290, 180, title)
        d.node(k + "a", icon, x + 50, 250, "app servers" if icon == "server" else "bad deploy ✗", size=48)
        d.node(k + "d", "db", x + 190, 250, "its own DB", size=48)
        d.edge(k + "a", k + "d", color=GREY)
        anchor(d, k + "top", x + 145, 200)
        d.edge("r", k + "top", color=BAD if kind == "secure" else GOOD)
    d.box("n", 30, 400, 940, 60, "A bad deploy, a poison request or an overload in cell 3 hurts about a third of customers, not everyone.\nRoll out changes one cell at a time. AWS, Slack and others use cells for their most critical services.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("token-bucket", "The token bucket rate limiter", 1000, 460,
                "Tokens drip into a bucket at a steady rate. Each request takes one. An empty bucket means \"slow down\".")
    d.box("refill", 380, 80, 240, 50, "+5 tokens every second\n(stops when the bucket is full)", **BLUEBOX)
    d.group("bucket", "panel", 380, 160, 240, 170, "Bucket: holds up to 10 tokens")
    for i in range(4):
        d.box(f"t{i}", 400 + i * 52, 230, 40, 40, "●", fill="#FEF3C7", stroke="#F59E0B", color="#B45309", header=True, size=16)
    d.note(500, 300, "4 tokens left right now", size=11, color=GREY, anchor="middle")
    anchor(d, "btop", 500, 160)
    anchor(d, "bl", 380, 245)
    anchor(d, "br", 620, 245)
    d.edge("refill", "btop", color=BLUE)
    d.node("u", "user", 70, 215, "Ben's requests")
    d.edge("u", "bl", "each takes 1 token", color=GREY)
    d.box("ok", 700, 165, 270, 60, "Token available\n→ request allowed", **OKBOX)
    d.box("no", 700, 265, 270, 60, "Bucket empty\n→ 429 Too Many Requests", **BADBOX)
    d.edge("br", "ok", color=GOOD)
    d.edge("br", "no", color=BAD)
    d.box("n", 30, 360, 940, 70, "Bursts are fine, abuse isn't\nBen can send 10 requests at once (a full bucket), but over time he can't average more than 5 per second.\nTwo numbers to tune: the refill rate (the average limit) and the bucket size (the largest burst).", **INFO)
    d.write(OUT)

    d = Diagram("fixed-window-burst", "The weakness of fixed windows", 1000, 430,
                "Limit: 100 requests per minute, counted in fixed windows (00:00–00:59, 01:00–01:59…). Watch the boundary.")
    x0, ps = 120, 6.5

    def X(s):
        return x0 + s * ps
    d.box("w1", X(0), 110, 60 * ps - 4, 150, "Window 1: allows 100", fill="#F8FAFC", stroke="#CBD5E1", color="#64748B", header=True, size=12)
    d.box("w2", X(60), 110, 60 * ps, 150, "Window 2: allows 100", fill="#F8FAFC", stroke="#CBD5E1", color="#64748B", header=True, size=12)
    d.box("b1", X(58), 150, 12, 110, "", **FILL_BAD)
    d.box("b2", X(60) + 2, 150, 12, 110, "", **FILL_BAD)
    d.note(X(59), 100, "100 at 00:59 + 100 at 01:00", size=12, color=BAD, anchor="middle", weight="bold")
    d.box("ax", X(0), 270, 120 * ps, 2, "", fill="#94A3B8", stroke="#94A3B8")
    for s, lab in [(0, "00:00"), (30, "00:30"), (60, "01:00"), (90, "01:30"), (120, "02:00")]:
        d.note(X(s), 290, lab, size=11, anchor="middle")
    d.box("k1", 30, 320, 455, 85, "Fixed window\nSimple (one counter per window), but 200 requests\ncan get through in 2 seconds, double the limit.", **WARN)
    d.box("k2", 515, 320, 455, 85, "Sliding window / token bucket\nCount over the last 60 seconds at any moment, or use\na token bucket: bursts at the boundary are capped.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("goodput-collapse", "Load shedding keeps useful work flowing when overloaded", 1000, 470,
                "Goodput = requests that succeed in time. Past capacity, a server that accepts everything ends up finishing almost nothing.")
    loads = ["50%", "100%", "150%", "200%"]
    for k, x0, title, vals in [("a", 30, "Accepts everything", [50, 100, 45, 10]), ("b", 515, "Sheds load above capacity", [50, 100, 97, 95])]:
        d.group(k, "secure" if k == "a" else "panel", x0, 75, 455, 290, title)
        base = 315
        for i, v in enumerate(vals):
            h = v * 1.8
            x = x0 + 50 + i * 95
            st = FILL_OK if (v >= 90 or i < 2) else FILL_BAD
            d.box(f"{k}{i}", x, base - h, 60, h, "", **st)
            d.note(x + 30, base - h - 8, f"{v}%", size=11, color="#0F172A", anchor="middle", weight="bold")
            d.note(x + 30, base + 18, loads[i], size=11, anchor="middle")
        d.note(x0 + 227, base + 38, "offered load (100% = capacity)", size=11, color=GREY, anchor="middle")
    d.box("k1", 30, 385, 455, 65, "Queues grow, every request gets slow, clients\ntime out and retry: work is done but nobody gets it.", **BADBOX)
    d.box("k2", 515, 385, 455, 65, "Extra requests get a fast 503 (or low-priority ones\nare dropped), so the rest finish in time.", **OKBOX)
    d.write(OUT)

    d = Diagram("graceful-degradation", "Graceful degradation: lose features, not the page", 1000, 470,
                "A product page depends on many services. When some fail, the page still sells, with less decoration.")
    sections = [("Title, price, photos", "core"), ("Buy button", "core"), ("Reviews", "opt"), ("Recommended for you", "opt"), ("Recently viewed", "opt")]
    degraded = {"Reviews": ("Reviews: cached copy from 2 h ago", WARN), "Recommended for you": ("Recommended → popular items (static list)", WARN),
                "Recently viewed": ("Recently viewed: hidden", GREYBOX)}
    for k, x0, title, kind in [("a", 30, "Everything healthy", "panel"), ("b", 515, "Reviews and recommendation services down", "secure")]:
        d.group(k, kind, x0, 75, 455, 320, title)
        for i, (name, typ) in enumerate(sections):
            if k == "b" and name in degraded:
                text, st = degraded[name]
            else:
                text, st = name + ("  ✓" if k == "b" else ""), (OKBOX if typ == "core" else BLUEBOX)
            d.box(f"{k}{i}", x0 + 20, 115 + i * 54, 415, 44, text, **st)
    d.box("n", 30, 410, 940, 45, "Decide in advance which parts are core (must work) and which are optional (can be cached, simplified or hidden).", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("active-passive-vs-active", "Active-passive vs active-active", 1000, 470,
                "Two ways to keep a spare copy of a whole system. They differ in whether the spare serves traffic before a failure.")
    d.group("a", "panel", 30, 75, 455, 290, "Active-passive")
    d.node("au", "users", 60, 180, "all users")
    d.node("ap", "cloud", 330, 110, "Primary (active)\n100% of traffic")
    d.node("as", "cloud", 330, 260, "Standby (passive)\nidle, kept in sync")
    d.edge("au", "ap", color=GOOD)
    d.edge("ap", "as", "replication", color=GREY, dashed=True)
    d.group("b", "panel", 515, 75, 455, 290, "Active-active")
    d.node("bu", "users", 545, 180, "all users")
    d.node("b1", "cloud", 815, 110, "Region A (active)\n~50% of traffic")
    d.node("b2", "cloud", 815, 260, "Region B (active)\n~50% of traffic")
    d.edge("bu", "b1", color=GOOD)
    d.edge("bu", "b2", color=GOOD)
    d.edge("b1", "b2", "two-way sync", color=GREY, dashed=True, both=True)
    d.box("ka", 30, 385, 455, 70, "Simpler (one writer), but the standby is unproven\nuntil you fail over, and failover takes minutes.", **WARN)
    d.box("kb", 515, 385, 455, 70, "Both copies are always tested and failover is fast,\nbut writes in two places need conflict handling.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("rpo-rto-timeline", "RPO and RTO on one timeline", 1000, 420,
                "The last backup was at 02:00. A disaster hits at 05:00. Service is back at 07:00.")
    x0, ph = 100, 100

    def X(h):
        return x0 + h * ph
    d.box("ax", X(0), 230, 8 * ph, 2, "", fill="#94A3B8", stroke="#94A3B8")
    for h in range(9):
        d.note(X(h), 252, f"0{h}:00", size=11, anchor="middle")
    d.box("rpo", X(2), 150, X(5) - X(2), 60, "RPO: up to 3 hours of data lost", fill="#FEF3C7", stroke="#F59E0B", color="#78350F", header=True, size=12)
    d.box("rto", X(5), 150, X(7) - X(5), 60, "RTO: 2 hours down", fill="#FEE2E2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    for h, text, color in [(2, "last backup", BLUE), (5, "disaster", BAD), (7, "restored", GOOD)]:
        d.box(f"m{h}", X(h) - 1, 95, 3, 135, "", fill=color, stroke=color)
        d.note(X(h), 88, text, size=12, color=color, anchor="middle", weight="bold")
    d.box("k1", 30, 290, 455, 105, "RPO (recovery point objective)\nHow much recent data you can afford to lose.\nSet by how often you back up or replicate:\nnightly backups → up to 24 h; streaming replicas → seconds.", **WARN)
    d.box("k2", 515, 290, 455, 105, "RTO (recovery time objective)\nHow long you can afford to be down.\nSet by how ready the spare is and how automated\nthe failover: restore from backup → hours; hot standby → minutes.", **BADBOX)
    d.write(OUT)

    d = Diagram("dr-strategies", "Four disaster-recovery strategies", 1000, 420,
                "From cheapest and slowest to recover, to most expensive and fastest. Pick by each system's RPO and RTO.")
    strategies = [("Backup and restore", "Backups copied to another region;\nrebuild everything after a disaster.", "RTO: hours to a day\nRPO: hours (last backup)\nCost: $", WARN),
                  ("Pilot light", "Data replicated continuously;\nservers defined but switched off\nuntil needed.", "RTO: tens of minutes\nRPO: minutes\nCost: $$", INFO),
                  ("Warm standby", "A smaller, fully working copy\nruns all the time; scale it up\nduring failover.", "RTO: minutes\nRPO: seconds\nCost: $$$", BLUEBOX),
                  ("Multi-site active-active", "Full capacity in two or more\nregions, all serving traffic.", "RTO: ~zero\nRPO: ~zero to seconds\nCost: $$$$", OKBOX)]
    for i, (title, body, nums, st) in enumerate(strategies):
        d.box(f"s{i}", 30 + i * 242, 85, 215, 120, f"{title}\n{body}", **st)
        d.box(f"n{i}", 30 + i * 242, 215, 215, 80, nums, fill="#FFFFFF", stroke="#CBD5E1", color="#0F172A", align="left", size=12)
    anchor(d, "l", 40, 330)
    anchor(d, "r", 960, 330)
    d.edge("l", "r", "more cost and complexity  ·  faster recovery, less data lost", color=GREY, width=2)
    d.box("tip", 30, 360, 940, 40, "Most companies mix them: active-active for checkout, warm standby for internal tools, backup-and-restore for analytics.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("chaos-loop", "A chaos experiment is a controlled science experiment", 1000, 440,
                "Break things on purpose, in small and safe ways, to find weaknesses before real failures find them for you.")
    steps = [("s1", 30, 85, "① Define steady state\nwhat \"healthy\" looks like in numbers:\n99.9% of checkouts succeed, p99 < 300 ms", BLUEBOX),
             ("s2", 545, 85, "② Make a hypothesis\n\"If we lose one availability zone,\ncheckout stays within steady state.\"", INFO),
             ("s3", 545, 280, "③ Inject a real fault, small blast radius\nstop instances in one zone, for 5% of\ntraffic, with an automatic abort", WARN),
             ("s4", 30, 280, "④ Observe and learn\ndid the numbers hold? Fix what broke,\nthen widen the experiment", OKBOX)]
    for k, x, y, text, st in steps:
        d.box(k, x, y, 425, 100, text, **st)
    d.edge("s1", "s2", color=GREY)
    d.edge("s2", "s3", color=GREY)
    d.edge("s3", "s4", color=GREY)
    d.edge("s4", "s1", color=GREY)
    d.box("stop", 395, 205, 210, 50, "Big red button: stop the\nexperiment if users suffer", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=11)
    d.write(OUT)


def extras(OUT):
    # ---------------------------------------------------------------- failure domains
    d = Diagram("failure-domains", "Failure domains: spread copies so one failure can't take them all", 1000, 500,
                "Things inside the same box can fail together. Put each replica in a different zone, and racks apart within a zone.")
    d.group("reg", "region", 30, 75, 940, 330, "Region (e.g. ap-south-1, Mumbai)")
    for z, zn in enumerate("abc"):
        zx = 50 + z * 305
        d.group(f"z{z}", "az", zx, 105, 290, 280, f"Availability zone {zn}: own power, cooling, network")
        for r in range(2):
            rx = zx + 15 + r * 135
            d.group(f"r{z}{r}", "plain", rx, 140, 125, 230, f"Rack {r + 1}")
            for s in range(2):
                is_rep = (r == z % 2 and s == 0)
                icon = "db" if is_rep else "server"
                label = f"replica {z + 1}" if is_rep else "server"
                d.node(f"s{z}{r}{s}", icon, rx + 40, 175 + s * 95, label, size=44)
    d.box("k1", 30, 420, 300, 60, "Server fails → the other two\nreplicas carry on", **OKBOX)
    d.box("k2", 350, 420, 300, 60, "Rack or whole zone fails → still\ntwo replicas in other zones", **OKBOX)
    d.box("k3", 670, 420, 300, 60, "Whole region fails → needs a\ncopy in another region (DR)", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- distributed rate limiter
    d = Diagram("shared-rate-limiter", "A rate limiter shared by every API server", 1000, 490,
                "All servers check and update the same counter in Redis, so a client gets its limit once, not once per server.")
    d.node("u", "users", 40, 190, "API clients")
    d.node("lb", "lb", 190, 190, "Load balancer")
    for i in range(3):
        d.node(f"s{i}", "server", 390, 100 + i * 90, f"API server {i + 1}", size=44)
        d.edge("lb", f"s{i}", color=GREY)
        d.edge(f"s{i}", "rd", color=HOT, both=True)
    d.node("rd", "cache", 600, 190, "Redis\nrl:{api_key}")
    d.box("code", 740, 120, 230, 160, "per request, atomically:\nEVALSHA token_bucket\n  KEYS rl:key_abc\n  ARGV rate=16.7/s\n       burst=200\n→ 1 allow / 0 deny", **CODE)
    d.edge("u", "lb", color=BLUE)
    d.box("bad", 30, 380, 455, 80, "Without a shared store\nEach of 3 servers counts alone, so a client spread\nacross them gets up to 3× its limit.", **BADBOX)
    d.box("ok", 515, 380, 455, 80, "With Redis + one atomic script\nOne count per key for the whole fleet. If Redis is\ndown, fall back to a local limit of 1/3 each.", **OKBOX)
    d.write(OUT)


def build(OUT):
    _build(OUT)
    extras(OUT)
