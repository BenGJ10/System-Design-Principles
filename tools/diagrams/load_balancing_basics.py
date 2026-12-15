"""Beginner 'fundamentals' diagrams for Load Balancing/ (chapter 3). Built from load_balancing.py."""
from gen import Diagram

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
HIDDEN = dict(fill="#F1F5F9", stroke="#CBD5E1", color="#94A3B8", mono=True, align="left", size=12, dashed=True)
CHIP_FAST = dict(fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True, size=11)
CHIP_SLOW = dict(fill="#FFF7ED", stroke="#FB923C", color="#9A3412", header=True, size=11)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("checkout-counters", "One checkout counter vs many, with someone directing the queue", 1000, 540,
                "A load balancer is the person at the front of a supermarket queue sending each shopper to a free, open counter.")
    d.group("a", "secure", 30, 75, 455, 330, "One server: everyone waits in one line")
    d.node("au", "users", 70, 190, "Ben, Anna, Wilson…")
    d.node("as", "server", 370, 190, "One server\n(overloaded)")
    d.edge("au", "as", "one long queue", color=BAD, width=2.2)
    d.group("b", "panel", 515, 75, 455, 330, "A load balancer: one entrance, many counters")
    d.node("bu", "users", 535, 190, "Ben, Anna, Wilson…")
    d.node("lb", "lb", 690, 190, "Load balancer")
    for i, (k, icon, label) in enumerate([("1", "server", "Server 1"), ("2", "server", "Server 2"),
                                          ("3", "server-down", "Server 3 ✗"), ("4", "server", "Server 4")]):
        d.node("s" + k, icon, 890, 100 + i * 75, label, size=44)
    d.edge("bu", "lb", color=BLUE)
    d.edge("lb", "s1", color=GOOD)
    d.edge("lb", "s2", color=GOOD)
    d.edge("lb", "s3", color=GREY, dashed=True)
    d.edge("lb", "s4", color=GOOD)
    d.box("ab", 30, 425, 455, 85, "Slow, and fragile\nAt busy times the queue grows. If that one counter\ncloses (crash, deploy), nobody is served.", **BADBOX)
    d.box("bb", 515, 425, 455, 85, "Fast, and keeps going\nWork is shared out, closed counters are skipped,\nand you can open more counters on busy days.", **OKBOX)
    d.write(OUT)

    d = Diagram("one-address", "Clients know one address; servers can come and go", 1000, 470,
                "DNS gives everyone the load balancer's address. The servers behind it sit on a private network and can change freely.")
    d.box("dns", 30, 90, 440, 56, "api.example.com  →  52.10.20.30\n(DNS returns the load balancer's address)", **CODE)
    d.node("u", "users", 50, 230, "Ben, Bless, Jerome…")
    d.node("lb", "lb", 300, 230, "Load balancer\n52.10.20.30")
    d.group("priv", "secure", 500, 75, 470, 360, "Private network: not reachable from the internet")
    servers = [("s1", "server", "10.0.1.11", 95), ("s2", "server", "10.0.1.12", 175),
               ("s3", "server", "10.0.1.13", 255), ("s4", "server", "10.0.1.14 (new)", 335)]
    for k, icon, label, y in servers:
        d.node(k, icon, 560, y, label, size=44)
    d.edge("u", "lb", "HTTPS", color=BLUE)
    d.edge("lb", "s1", color=GOOD)
    d.edge("lb", "s2", color=GOOD)
    d.edge("lb", "s3", color=GOOD)
    d.edge("lb", "s4", "just added", color=GOOD, dashed=True)
    d.box("why", 710, 130, 235, 210, "Why this matters\nClients never see these\naddresses. You can add server 4\non a busy day, or take\nserver 2 out for a deploy,\nand the address users\nconnect to never changes.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("l4-vs-l7-view", "What an L4 and an L7 load balancer can see", 1000, 560,
                "An L4 load balancer only reads the outside of the envelope. An L7 load balancer opens it and reads the HTTP request.")
    d.group("a", "panel", 30, 75, 455, 345, "L4 load balancer")
    d.box("av", 50, 110, 415, 90, "Reads: addresses and ports\nfrom 49.36.10.7 : 51514\nto   52.10.20.30 : 443   (TCP)", fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, header=True, align="left", size=12)
    d.box("ah", 50, 215, 415, 95, "Not read\nGET /cart/checkout\nHost: shop.example.com\nCookie: session=…", **HIDDEN)
    d.box("ad", 50, 325, 415, 75, "Decides once per connection\n\"send this whole connection to server 2\"", **BLUEBOX)
    d.group("b", "panel", 515, 75, 455, 345, "L7 load balancer")
    d.box("bv", 535, 110, 415, 130, "Reads: the whole HTTP request\nfrom 49.36.10.7 → :443\nGET /cart/checkout\nHost: shop.example.com\nCookie: session=…", fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, header=True, align="left", size=12)
    d.box("bd", 535, 255, 415, 145, "Decides for every request\n/cart/*   → cart servers\n/images/* → image servers\nadmin.shop.example.com → admin app\nsame client, different servers", **OKBOX)
    d.box("k1", 30, 440, 455, 85, "L4 = a mail sorter\nReads only the address on the envelope. Very fast,\nworks for any kind of letter (any TCP/UDP protocol).", **STEP)
    d.box("k2", 515, 440, 455, 85, "L7 = a receptionist\nOpens the letter and reads it before picking the right\ndepartment. Smarter, a little more work per request.", **STEP)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("rr-vs-least-conn", "Round robin vs least connections when some requests are slow", 1000, 600,
                "Seven requests arrive in order. Requests 1, 4 and 7 are slow exports (10 s); the others take 50 ms.")
    d.note(30, 104, "Arriving:", size=12, color=GREY, weight="bold")
    for i in range(7):
        slow = i in (0, 3, 6)
        d.box(f"r{i}", 110 + i * 52, 88, 42, 26, str(i + 1),
              **(CHIP_SLOW if slow else CHIP_FAST))
    d.box("key1", 500, 88, 26, 26, "", **CHIP_SLOW)
    d.note(534, 105, "slow export (10 s)", size=11, color=GREY)
    d.box("key2", 680, 88, 26, 26, "", **CHIP_FAST)
    d.note(714, 105, "quick request (50 ms)", size=11, color=GREY)

    d.group("a", "panel", 30, 135, 455, 330, "Round robin: deal them out in turn (A, B, C, A, B, C, A)")
    d.box("aA", 50, 175, 415, 80, "Server A got 1, 4, 7\nall three slow exports\nstill busy with 3", **BADBOX)
    d.box("aB", 50, 270, 415, 80, "Server B got 2, 5\nboth finished\nidle", **INFO)
    d.box("aC", 50, 365, 415, 80, "Server C got 3, 6\nboth finished\nidle", **INFO)
    d.group("b", "panel", 515, 135, 455, 330, "Least connections: send each to the least busy")
    d.box("bA", 535, 175, 415, 80, "Server A got 1, 5\none slow export\nbusy with 1", **OKBOX)
    d.box("bB", 535, 270, 415, 80, "Server B got 2, 4\none slow export\nbusy with 1", **OKBOX)
    d.box("bC", 535, 365, 415, 80, "Server C got 3, 6, 7\none slow export\nbusy with 1", **OKBOX)
    d.box("av", 30, 485, 455, 85, "Unlucky: one server does all the heavy work\nRound robin counts requests, not how long they take.\nGreat when every request costs about the same.", **WARN)
    d.box("bv", 515, 485, 455, 85, "Even: the heavy work is spread out\nThe load balancer tracks open requests per server\nand picks the server with the fewest.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("health-check-timeline", "How a health check takes a server out, and puts it back", 1000, 520,
                "Every 10 seconds the load balancer asks each server \"are you OK?\". One failed check isn't enough to act; a run of them is.")
    d.node("lb", "lb", 60, 90, "Load balancer")
    d.node("sv", "server", 880, 90, "Server 2")
    d.edge("lb", "sv", "GET /health  →  expects 200 OK within 2 s, every 10 s", color=BLUE, both=True)
    results = ["✓", "✓", "✗", "✗", "✗", "✗", "✓", "✓", "✓", "✓"]
    for i, r in enumerate(results):
        ok = r == "✓"
        d.box(f"c{i}", 40 + i * 92, 215, 70, 46, r,
              fill="#F0FDF4" if ok else "#FEF2F2", stroke="#86EFAC" if ok else "#FCA5A5",
              color="#166534" if ok else "#991B1B", header=True, size=16)
        d.note(75 + i * 92, 280, f"{i * 10} s", size=11, anchor="middle")
    d.note(40, 205, "Server 2's check results:", size=12, color=GREY, weight="bold")
    d.box("in1", 40, 300, 438, 36, "In service: gets traffic", fill="#DCFCE7", stroke="#86EFAC", color="#166534", header=True, size=12)
    d.box("out", 500, 300, 254, 36, "Out: no new traffic", fill="#FEE2E2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    d.box("in2", 776, 300, 162, 36, "Back in", fill="#DCFCE7", stroke="#86EFAC", color="#166534", header=True, size=12)
    d.box("k1", 30, 370, 455, 115, "Unhealthy threshold = 3\nThe 3rd failure in a row (at 40 s) removes the server.\nOne slow reply or a network blip doesn't, so\nservers aren't thrown out by accident.", **BADBOX)
    d.box("k2", 515, 370, 455, 115, "Healthy threshold = 2\nThe 2nd pass in a row (at 70 s) adds it back.\nWhile it's out, users never reach it: the other\nservers handle all the traffic.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("sticky-vs-shared", "Where should Ben's shopping cart live?", 1000, 540,
                "If a server keeps the cart in its own memory, the next request may land on a server that has never seen it.")
    panels = [("p", 30, "The problem", "secure"), ("s", 350, "Fix 1: sticky sessions", "panel"),
              ("r", 670, "Fix 2: a shared session store", "panel")]
    for k, x0, title, kind in panels:
        d.group(k, kind, x0, 75, 300, 330, title)
        ux, lx, sx = (x0 + 10, x0 + 80, x0 + 160) if k == "r" else (x0 + 15, x0 + 105, x0 + 215)
        d.node(k + "u", "user", ux, 205, "Ben", size=44)
        d.node(k + "l", "lb", lx, 205, "LB", size=44)
        d.node(k + "a", "server", sx, 120, "Server A", size=44)
        d.node(k + "b", "server", sx, 290, "Server B", size=44)
        d.edge(k + "u", k + "l", color=BLUE)
    d.note(267, 196, "cart: 2 items", size=11, color=GOOD, anchor="middle")
    d.note(267, 366, "cart: empty?!", size=11, color=BAD, anchor="middle")
    d.edge("pl", "pa", "1", color=GOOD)
    d.edge("pl", "pb", "2", color=BAD)
    d.note(587, 196, "cart: 2 items", size=11, color=GOOD, anchor="middle")
    d.edge("sl", "sa", "1, 2, 3…", color=GOOD)
    d.edge("sl", "sb", color="#CBD5E1", dashed=True)
    d.node("rc", "cache", 915, 205, "Redis\n(carts)", size=44)
    d.edge("rl", "ra", "1", color=GOOD)
    d.edge("rl", "rb", "2", color=GOOD)
    d.edge("ra", "rc", color=HOT, both=True)
    d.edge("rb", "rc", color=HOT, both=True)
    d.box("pv", 30, 425, 300, 85, "Ben added 2 items on A.\nThe next request went to B,\nwhich has no idea.", **BADBOX)
    d.box("sv", 350, 425, 300, 85, "Always send Ben to A.\nWorks, but if A dies the cart\nis lost, and load gets uneven.", **WARN)
    d.box("rv", 670, 425, 300, 85, "Keep the cart in Redis.\nAny server can serve Ben;\nservers stay stateless. Best.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("nearest-region-failover", "Send each user to the nearest healthy region", 1000, 530,
                "Like a pizza chain: orders go to the nearest outlet, and if one closes, the next nearest takes over.")
    users = [("in", "Ben (India)", 125), ("de", "Anna (Germany)", 225), ("us", "Jerome (USA)", 325)]
    regions = [("in", "Mumbai", 125), ("de", "Frankfurt", 225), ("us", "Virginia", 325)]
    for k, x0, title, kind in [("n", 30, "A normal day", "panel"), ("f", 515, "The Mumbai region goes down", "secure")]:
        d.group(k, kind, x0, 75, 455, 345, title)
        for uk, label, y in users:
            d.node(k + "u" + uk, "user", x0 + 30, y, label, size=44)
        for rk, label, y in regions:
            icon = "server-down" if (k == "f" and rk == "in") else "cloud"
            d.node(k + "r" + rk, icon, x0 + 370, y, label + (" ✗" if icon == "server-down" else ""), size=44)
    d.edge("nuin", "nrin", "~20 ms", color=GOOD)
    d.edge("nude", "nrde", "~15 ms", color=GOOD)
    d.edge("nuus", "nrus", "~20 ms", color=GOOD)
    d.edge("fuin", "frde", "rerouted: ~120 ms", color=HOT, dashed=True)
    d.edge("fude", "frde", color=GOOD)
    d.edge("fuus", "frus", color=GOOD)
    d.box("nb", 30, 440, 455, 65, "Everyone gets a short trip\nLower latency for users all over the world.", **OKBOX)
    d.box("fb", 515, 440, 455, 65, "Slower for Ben, but still working\nThe global load balancer stops sending users to Mumbai.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("three-middlemen", "One request, three middlemen, three different questions", 1000, 460,
                "They overlap a lot (one product can do all three), but each one exists to answer a different question.")
    d.node("u", "user", 40, 110, "Ben")
    d.node("rp", "proxy", 262, 110, "Reverse proxy")
    d.node("gw", "gateway", 482, 110, "API gateway")
    d.node("lb", "lb", 702, 110, "Load balancer")
    for i in range(3):
        d.node(f"s{i}", "server", 900, 70 + i * 70, f"copy {i + 1}", size=40)
    d.edge("u", "rp", color=BLUE)
    d.edge("rp", "gw", color=BLUE)
    d.edge("gw", "lb", color=BLUE)
    for i in range(3):
        d.edge("lb", f"s{i}", color=GOOD)
    d.box("q1", 190, 285, 200, 140, "The doorman\n\"Can I deal with this\nhere?\" HTTPS, caching,\ncompression, hiding\nthe building.", **BLUEBOX)
    d.box("q2", 410, 285, 200, 140, "The front desk\n\"Who are you, are you\nallowed, and which\ndepartment do you\nneed?\"", **WARN)
    d.box("q3", 630, 285, 200, 140, "The floor manager\n\"Which of these\nidentical staff is free\nand well right now?\"", **OKBOX)
    d.write(OUT)


def extras(OUT):
    import math
    d = Diagram("autoscaling-timeline", "Auto scaling through a working day", 1000, 520,
                "Target tracking aims for about 60% utilization per server. Each server handles about 1,000 requests per second.")
    demand = [1500, 2500, 4200, 6000, 7000, 6800, 6500, 7200, 5000, 3500, 2500, 1800]
    servers = [3, 3, 5, 7, 10, 12, 12, 11, 12, 12, 9, 6]
    base, sc = 380, 0.02
    for i, (dm, n) in enumerate(zip(demand, servers)):
        x = 110 + i * 72
        cap = n * 1000
        d.box(f"c{i}", x, base - cap * sc, 56, cap * sc, "", fill="#DBEAFE", stroke="#93C5FD")
        hot = dm / cap > 0.8
        st = dict(fill="#F97316" if hot else "#FDBA74", stroke="#EA580C")
        d.box(f"d{i}", x + 14, base - dm * sc, 28, dm * sc, "", **st)
        d.note(x + 28, base - cap * sc - 8, f"{n} srv", size=11, color="#1E3A8A", anchor="middle", weight="bold")
        d.note(x + 28, base + 18, f"{6 + i:02d}:00", size=11, anchor="middle")
    d.box("axis", 100, base, 12 * 72, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.box("l1", 110, 76, 18, 14, "", fill="#DBEAFE", stroke="#93C5FD")
    d.note(134, 88, "capacity (servers × 1,000 req/s)", size=11)
    d.box("l2", 380, 76, 18, 14, "", fill="#FDBA74", stroke="#EA580C")
    d.note(404, 88, "demand", size=11)
    d.box("l3", 480, 76, 18, 14, "", fill="#F97316", stroke="#EA580C")
    d.note(504, 88, "demand above 80% of capacity: new servers still warming up", size=11)
    d.box("k1", 30, 415, 300, 85, "Scale out fast\nAdd servers as soon as utilization\nrises; they take minutes to boot\nand warm up.", **OKBOX)
    d.box("k2", 350, 415, 300, 85, "Scale in slowly\nA cooldown (e.g. 10 min) keeps 12\nservers through 14:00–15:00 in case\ntraffic comes back, avoiding flapping.", **BLUEBOX)
    d.box("k3", 670, 415, 300, 85, "Plan for known peaks\nScheduled scaling adds servers before\nthe 08:00 ramp, so the morning\nisn't spent running hot.", **WARN)
    d.write(OUT)
