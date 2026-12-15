"""Beginner 'fundamentals' diagrams for Caching/ (chapter 5). Built from caching.py."""
import math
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
TABLE = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, align="left", size=12)
DOT = dict(fill="#94A3B8", stroke="#94A3B8")


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("fridge-vs-supermarket", "A cache is your fridge; the database is the supermarket", 1000, 450,
                "Check the close, small, fast place first. Only on a miss do you make the slow trip, and you bring back extra.")
    d.node("ben", "user", 70, 190, "Ben (hungry)")
    d.node("fr", "cache", 450, 95, "Fridge = cache\nsmall, close, fast")
    d.node("sh", "db", 450, 290, "Supermarket = database\nhas everything, far away")
    d.edge("ben", "fr", "① check the fridge: HIT → eat now", color=GOOD)
    d.edge("ben", "sh", "② MISS → go to the shop (30 min)", color=HOT)
    d.edge("sh", "fr", "③ keep a copy", color=GREY, dashed=True)
    d.box("map", 640, 95, 330, 270, "In software\nfridge → memory, Redis (~0.5 ms)\nsupermarket → database (~5–50 ms)\nhit → the data was in the cache\nmiss → not there: fetch it, store it\nmilk going off → expiry (TTL)\nfridge full → throw something out\n(eviction)", **INFO)
    d.write(OUT)

    d = Diagram("speed-ladder", "Why caches help: how long things take, at human scale", 1000, 520,
                "Stretch time so that 1 nanosecond becomes 1 second (bars on a log scale). Memory is a short wait; a database query is a long trip.")
    d.note(30, 92, "Operation", size=12, color=GREY, weight="bold")
    d.note(330, 92, "Real time", size=12, color=GREY, weight="bold")
    d.note(470, 92, "If 1 ns were 1 second", size=12, color=GREY, weight="bold")
    rows = [("Read from the CPU's own cache", "1 ns", 1, "1 second", GOOD),
            ("Read from RAM (in-process cache)", "100 ns", 100, "under 2 minutes", GOOD),
            ("Read from an SSD", "100 µs", 1e5, "1 day", HOT),
            ("Ask Redis over the network", "0.5 ms", 5e5, "6 days", HOT),
            ("Run a database query", "5 ms", 5e6, "2 months", BAD),
            ("Round trip India ↔ USA", "200 ms", 2e8, "6 years", BAD)]
    for i, (op, real, ns, human, color) in enumerate(rows):
        y = 105 + i * 62
        d.box(f"o{i}", 30, y, 280, 46, op, fill="#FFFFFF", stroke="#CBD5E1", color="#0F172A", align="left", size=12)
        d.box(f"t{i}", 330, y, 120, 46, real, fill="#F8FAFC", stroke="#CBD5E1", color="#0F172A", mono=True, size=12)
        w = int(50 + 45 * math.log10(ns))
        d.box(f"b{i}", 470, y + 6, w, 34, "", fill=color, stroke=color)
        d.note(470 + w + 12, y + 28, human, size=12, color="#0F172A", weight="bold")
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("local-vs-shared-cache", "Each server's own cache vs one shared cache", 1000, 490,
                "Wilson lowered a price to ₹800. Local caches on different servers can disagree; a shared cache gives one answer.")
    d.group("a", "secure", 30, 75, 455, 310, "Local (in-process): each server keeps its own copy")
    vals = [("₹1000", BADBOX), ("₹800", OKBOX), ("₹1000", BADBOX)]
    for i, (v, st) in enumerate(vals):
        y = 110 + i * 90
        d.node(f"as{i}", "server", 60, y, f"Server {i + 1}", size=44)
        d.box(f"ac{i}", 150, y + 4, 300, 38, f"local cache: price = {v}", **st)
    d.group("b", "panel", 515, 75, 455, 310, "Shared (distributed): one copy for all servers")
    for i in range(3):
        d.node(f"bs{i}", "server", 545, 110 + i * 90, f"Server {i + 1}", size=44)
    d.node("br", "cache", 830, 200, "Redis\nprice = ₹800", size=52)
    for i in range(3):
        d.edge(f"bs{i}", "br", color=GOOD)
    d.box("av", 30, 405, 455, 60, "Fastest (no network), but copies can disagree,\nand every server warms up its own cache.", **WARN)
    d.box("bv", 515, 405, 455, 60, "One answer for everyone, survives app restarts.\nCosts a network hop (~0.5 ms) per read.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("stale-after-write", "Why you need a write strategy: the cache doesn't know the data changed", 1000, 500,
                "Ben renames himself. The database is updated, but nobody tells the cache, so Anna still sees the old name.")
    lanes = [("app", "App", 130), ("db", "Database", 500), ("ca", "Cache", 870)]
    for k, label, x in lanes:
        d.box(k, x - 70, 85, 140, 36, label, fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
        d.box(k + "e", x - 1, 380, 2, 2, "", **DOT)
        d.edge(k, k + "e", arrow=False, dashed=True, color="#CBD5E1")

    def msg(i, x1, x2, y, label, color):
        d.box(f"m{i}a", x1 - 1, y - 1, 2, 2, "", fill=color, stroke=color)
        d.box(f"m{i}b", x2 - 1, y - 1, 2, 2, "", fill=color, stroke=color)
        d.edge(f"m{i}a", f"m{i}b", label, color=color)
    msg(1, 130, 500, 170, "① Ben saves: name = 'Ben G'", BLUE)
    d.box("dbs", 425, 213, 150, 30, "name = Ben G", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=12)
    d.box("cas", 795, 213, 150, 30, "name = Ben", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    msg(2, 130, 870, 285, "② Anna opens Ben's profile: GET user:1", BLUE)
    msg(3, 870, 130, 340, "③ 'Ben' (old!)", BAD)
    d.box("f1", 30, 405, 300, 70, "Cache-aside: delete the key\nafter writing the database", **OKBOX)
    d.box("f2", 350, 405, 300, 70, "Write-through: write the cache\nand the database together", **OKBOX)
    d.box("f3", 670, 405, 300, 70, "TTL: let it expire on its own\n(stale until then)", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("who-gets-evicted", "The cache is full and a new item arrives. Who leaves?", 1000, 480,
                "Each eviction policy answers differently for the same four items.")
    d.box("t", 30, 85, 560, 150, "key           added   last used   times used\nprofile:ben   09:00   09:58       40\nprice:7       09:10   09:59        2\nhome-banner   09:20   09:30       95\nnews:today    09:40   09:41        1",
          **TABLE)
    d.box("new", 640, 120, 330, 80, "New: cart:anna wants in\nThe cache holds only 4 items.", **WARN)
    d.edge("new", "t", color=HOT, dashed=True)
    pol = [("FIFO", "first in, first out", "evicts profile:ben", "oldest, even though it's\nused all the time", BADBOX),
           ("LRU", "least recently used", "evicts home-banner", "not touched since 09:30", OKBOX),
           ("LFU", "least frequently used", "evicts news:today", "used only once", OKBOX),
           ("Random", "pick any", "evicts whichever", "cheap, and often fine", INFO)]
    for i, (n, desc, who, why, st) in enumerate(pol):
        d.box(f"p{i}", 30 + i * 242, 260, 215, 115, f"{n}\n{desc}\n→ {who}\n{why}", **st)
    d.box("n", 30, 395, 940, 55, "The usual default is LRU (or a close approximation): what was used recently will probably be used again soon.", **BLUEBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("ttl-staleness-window", "How long can a cached value be wrong?", 1000, 470,
                "Wilson lowers a price from ₹1000 to ₹800 at 20 s. The cached copy was stored at 0 s with a 60-second TTL.")
    x0, sc = 230, 12  # 12 px per second
    def seg(k, y, t1, t2, text, style):
        d.box(k, x0 + t1 * sc, y, (t2 - t1) * sc, 44, text, **style)
    rows = [("Database", 110), ("Cache, TTL only", 190), ("Cache, deleted on write", 270)]
    for label, y in rows:
        d.note(30, y + 27, label, size=12, color="#0F172A", weight="bold")
    neutral = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, size=12)
    seg("d1", 110, 0, 20, "₹1000", neutral)
    seg("d2", 110, 20, 60, "₹800", dict(OKBOX, align="center"))
    seg("t1", 190, 0, 20, "₹1000", neutral)
    seg("t2", 190, 20, 60, "₹1000  (stale for 40 s)", dict(BADBOX, align="center"))
    seg("e1", 270, 0, 20, "₹1000", neutral)
    seg("e2", 270, 20, 22, "", dict(fill="#FFFBEB", stroke="#FCD34D"))
    seg("e3", 270, 22, 60, "₹800  (fresh almost at once)", dict(OKBOX, align="center"))
    for t in range(0, 61, 10):
        d.note(x0 + t * sc, 345, f"{t} s", size=11, anchor="middle")
    d.box("ev", x0 + 20 * sc - 1, 100, 2, 225, "", fill=HOT, stroke=HOT)
    d.note(x0 + 20 * sc, 95, "price changes", size=11, color=HOT, anchor="middle", weight="bold")
    d.box("k1", 30, 375, 455, 70, "TTL alone\nSimple, but stale for up to the whole TTL.", **WARN)
    d.box("k2", 515, 375, 455, 70, "Delete on write (plus a TTL as a safety net)\nFresh almost at once; every writer must remember.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("three-cache-problems", "Three ways a cache lets the flood through to the database", 1000, 470,
                "In all three, the cache stops absorbing reads and the database suddenly gets traffic it was never sized for.")
    probs = [("a", "Stampede", "One very popular key expires.\nThousands of requests miss at\nthe same moment and all query\nthe database for it.", "Fix: let one request refresh it\n(a lock), others wait or get the\nold value."),
             ("b", "Penetration", "Requests for things that don't\nexist (user:99999999). Nothing\nis ever cached, so every one\nreaches the database.", "Fix: cache \"not found\" for a\nshort time; check IDs with a\nBloom filter."),
             ("c", "Avalanche", "Many keys expire at once (all\nloaded at 09:00 with a 1-hour\nTTL), or the cache restarts\nempty.", "Fix: add random jitter to TTLs;\nkeep the cache replicated and\nwarm it up.")]
    for i, (k, title, body, fix) in enumerate(probs):
        x = 30 + i * 320
        d.group(k, "panel", x, 75, 300, 370, title)
        d.node(k + "u", "users", x + 20, 115, "many users", size=44)
        d.node(k + "c", "cache", x + 128, 115, "cache", size=44)
        d.node(k + "d", "db", x + 236, 115, "database", size=44)
        d.edge(k + "u", k + "c", color=BLUE)
        d.edge(k + "c", k + "d", color=BAD, width=2.4)
        d.box(k + "b", x + 15, 205, 270, 115, body, fill="#FFFFFF", stroke="#CBD5E1", color="#1E293B", align="left", size=12)
        d.box(k + "f", x + 15, 335, 270, 90, fix, **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("redis-as-dictionary", "Redis is a giant, very fast dictionary kept in memory", 1000, 430,
                "Every value is stored under a key. Values can be simple strings or structures such as hashes, lists and sorted sets.")
    d.node("r", "cache", 50, 165, "Redis\n(all in RAM)")
    d.box("dict", 190, 85, 780, 155, "key              value                              type\nuser:42:name     \"Ben\"                              string\nsession:9f2c     {user: 42, cart_items: 3}          hash\nfeed:42          [post:9, post:7, post:3]           list\nleaderboard      Ben 980 · Anna 940 · Jerome 910    sorted set\nonline           {Ben, Bless, Wilson}               set",
          **CODE)
    d.edge("r", "dict", color=GREY)
    d.box("cmd", 190, 260, 450, 140, "SET user:42:name \"Ben\" EX 3600\nGET user:42:name        → \"Ben\"\nINCR page:views         → 1042\nZADD leaderboard 980 Ben\nZRANGE leaderboard 0 2 REV WITHSCORES", **CODE)
    d.box("an", 660, 260, 310, 140, "Like a coat check\nHand in a value, give it a key.\nAsk with the key, get it back in\nunder a millisecond. EX 3600 means\n\"throw it away after an hour\".", **INFO)
    d.write(OUT)
