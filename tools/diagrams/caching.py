"""Diagrams for Caching/ (chapter 5)."""
from gen import Diagram

CHAPTER_DIR = "Caching"
HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
BLUE = "#0891B2"
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=11)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=11)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=11)
INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=11)


def three(d, app_label="Application", cache_label="Cache (Redis)", db_label="Database", y=200):
    d.node("app", "app", 80, y, app_label)
    d.node("cache", "cache", 450, y - 110, cache_label)
    d.node("db", "db", 450, y + 120, db_label)


def _build(OUT):
    # 1. Hit and miss ------------------------------------------------------------------
    d = Diagram("cache-hit-miss", "Cache hit vs cache miss", 960, 470,
                "Check the fast cache first; only on a miss pay for the slow database, then remember the answer.")
    d.node("app", "app", 90, 190, "Application")
    d.node("cache", "cache", 470, 80, "Cache (in memory)\n~0.5 ms")
    d.node("db", "db", 470, 310, "Database (disk)\n~5–50 ms")
    d.edge("app", "cache", "① GET user:42", points=[(118, 108)])
    d.edge("cache", "app", "② HIT → return value", color=GOOD, points=[(380, 150), (190, 210)])
    d.edge("app", "db", "③ MISS → SELECT …", color=HOT, points=[(118, 338)])
    d.edge("db", "cache", "④ SET user:42 (TTL 10 min)", color=BLUE, dashed=True)
    d.box("ratio", 640, 150, 300, 160, "Hit ratio = hits / (hits + misses)\n\n95% hit ratio, 0.5 ms hit, 20 ms miss:\naverage ≈ 0.95×0.5 + 0.05×20.5\n         ≈ 1.5 ms, and the DB sees\n         only 1 in 20 reads",
          **INFO)
    d.write(OUT)

    # 2. Caching layers ------------------------------------------------------------------
    d = Diagram("caching-layers", "Where caches live along a request's path", 1000, 420,
                "Every layer can answer before the request travels further. The closer to the user, the faster.")
    layers = [
        ("b", "browser", 30, "Browser /\napp cache", "HTTP cache,\nlocalStorage"),
        ("cdn", "edge", 190, "CDN edge", "images, JS,\npublic pages"),
        ("rp", "proxy", 350, "Reverse proxy\n/ gateway", "whole HTTP\nresponses"),
        ("app", "app", 510, "App server\n(in-process)", "hot config,\nsmall lookups"),
        ("redis", "cache", 670, "Distributed\ncache (Redis)", "sessions, objects,\nquery results"),
        ("db", "db", 840, "Database\n(buffer pool)", "hot pages\nin RAM"),
    ]
    prev = None
    for nid, icon, x, label, what in layers:
        d.node(nid, icon, x + 22, 110, label)
        d.box(nid + "_w", x, 240, 120, 56, what, fill="#F8FAFC", stroke="#CBD5E1", size=11)
        if prev:
            d.edge(prev, nid)
        prev = nid
    d.note(30, 340, "← faster, closer to the user, harder to invalidate", color="#475569")
    d.note(970, 340, "closer to the data, easier to keep fresh →", color="#475569", anchor="end")
    d.note(500, 370, "Typical latency: ~0 ms (browser) · 10–30 ms (CDN) · ~1 ms (Redis) · 5–50 ms (DB query)", anchor="middle", color="#64748B")
    d.write(OUT)

    # 3–7. Read and write strategies ---------------------------------------------------------
    d = Diagram("cache-aside", "Cache-aside (lazy loading)", 960, 440,
                "The application talks to both. It loads data into the cache only when it's missing.")
    three(d)
    d.edge("app", "cache", "① get", points=[(108, 118)])
    d.edge("app", "db", "② on miss: read", color=HOT, points=[(108, 348)])
    d.edge("app", "cache", "③ set with TTL", color=BLUE, dashed=True, points=[(300, 228)])
    d.box("w", 640, 130, 300, 180, "On write\nupdate the DB, then DELETE the cache key\n(next read reloads it)\n\n+ only requested data is cached\n+ cache down? app still works\n− first read is always a miss\n− stale until TTL/delete", **INFO)
    d.write(OUT)

    d = Diagram("read-through", "Read-through", 960, 380,
                "The app only talks to the cache. On a miss, the cache itself loads from the database.")
    d.node("app", "app", 80, 200, "Application")
    d.node("cache", "cache", 330, 200, "Cache\n(with loader)")
    d.node("db", "db", 580, 200, "Database")
    d.edge("app", "cache", "① get(key)", both=True)
    d.edge("cache", "db", "② miss → cache loads", color=HOT, both=True)
    d.box("w", 690, 130, 250, 180, "+ simple app code: one\n  place to read from\n+ loading logic in one place\n− needs a cache that\n  supports loaders\n  (or a library wrapper)\n− first read still a miss", **dict(INFO, header=False))
    d.write(OUT)

    d = Diagram("write-through", "Write-through", 960, 380,
                "Every write goes to the cache and the database synchronously, so the cache is never stale.")
    d.node("app", "app", 80, 200, "Application")
    d.node("cache", "cache", 330, 200, "Cache")
    d.node("db", "db", 580, 200, "Database")
    d.edge("app", "cache", "① write")
    d.edge("cache", "db", "② write (sync)\nthen ack", color=HOT)
    d.box("w", 690, 130, 250, 180, "+ cache always fresh\n+ reads after writes hit\n− every write pays for\n  both (higher latency)\n− cache fills with data\n  that may never be read\n  (pair with TTL)", **dict(INFO, header=False))
    d.write(OUT)

    d = Diagram("write-back", "Write-back (write-behind)", 960, 380,
                "Writes go to the cache only; the cache flushes them to the database later, in batches.")
    d.node("app", "app", 80, 200, "Application")
    d.node("cache", "cache", 330, 200, "Cache\n(dirty entries)")
    d.node("db", "db", 580, 200, "Database")
    d.edge("app", "cache", "① write → ack fast", color=GOOD)
    d.edge("cache", "db", "② flush later\n(batched, async)", dashed=True, color=HOT)
    d.box("w", 690, 120, 250, 200, "+ fastest writes\n+ batching absorbs spikes\n  (e.g. view counters)\n− cache crash before flush\n  = DATA LOSS\n− DB is temporarily stale\n− more complex to run", **dict(WARN, header=False))
    d.write(OUT)

    d = Diagram("write-around", "Write-around", 960, 440,
                "Writes skip the cache and go straight to the database. The cache fills only on reads.")
    three(d)
    d.edge("app", "db", "① write directly", color=HOT, points=[(108, 348)])
    d.edge("app", "cache", "② later read: miss", dashed=True, points=[(108, 118)])
    d.box("w", 640, 130, 300, 180, "+ cache isn't flooded with data\n  that's written once, rarely read\n  (logs, bulk imports, archives)\n− a read right after a write\n  is always a miss\n− invalidate any old cached copy", **dict(INFO, header=False))
    d.write(OUT)

    # 8. LRU ---------------------------------------------------------------------------
    d = Diagram("lru-eviction", "LRU eviction: throw out what was used least recently", 1000, 460,
                "A full cache of 4 items, ordered from most recently used (left) to least recently used (right).")

    def row(prefix, y, items, label, highlight=None, evict=None, tail=True):
        d.note(40, y + 30, label, color="#0F172A", weight="bold")
        for i, k in enumerate(items):
            style = dict(fill="#FFFFFF", stroke="#94A3B8", header=True, size=13)
            if k == highlight:
                style = dict(fill="#F0FDF4", stroke="#22C55E", color="#166534", header=True, size=13)
            if k == evict:
                style = dict(fill="#FEF2F2", stroke="#EF4444", color="#991B1B", header=True, size=13, dashed=True)
            d.box(f"{prefix}{i}", 300 + i * 120, y + 5, 90, 44, k, **style)
        if tail:
            d.note(300 + len(items) * 120 + 5, y + 32, "← least recent", color="#64748B")

    d.note(345, 82, "most recent →", color="#64748B", anchor="middle")
    row("a", 90, ["D", "C", "B", "A"], "Start (full)")
    row("b", 190, ["B", "D", "C", "A"], "GET B → move to front", highlight="B")
    row("c", 290, ["E", "B", "D", "C"], "PUT E → evict A", highlight="E", tail=False)
    d.box("ev", 800, 290, 90, 44, "A", fill="#FEF2F2", stroke="#EF4444", color="#991B1B", header=True, size=13, dashed=True)
    d.note(845, 355, "evicted", color=BAD, anchor="middle")
    d.note(500, 420, "Implementation: hash map (key → node) + doubly linked list → O(1) get, put and evict.",
           anchor="middle", color="#475569")
    d.write(OUT)

    # 9. Invalidation -------------------------------------------------------------------------
    d = Diagram("cache-invalidation", "Two ways to invalidate on write", 1000, 470,
                "Either the application deletes the key, or a change-data-capture pipeline does it from the DB log.")
    d.group("a", "panel", 30, 75, 455, 360, "App-driven: update DB, then delete key")
    d.node("app", "app", 60, 200, "Application")
    d.node("db", "db", 340, 110, "Database")
    d.node("c", "cache", 340, 300, "Cache")
    d.edge("app", "db", "① UPDATE users …", color=HOT)
    d.edge("app", "c", "② DEL user:42", color=BAD)
    d.box("an", 50, 370, 415, 50, "Simple. Risk: the app crashes between ① and ②, so stale until TTL.", **WARN)
    d.group("b", "panel", 515, 75, 455, 360, "CDC-driven: DB log → consumer → cache")
    d.node("app2", "app", 545, 110, "Application")
    d.node("db2", "db", 730, 110, "Database")
    d.node("log", "log", 900, 110, "Change log\n(binlog / WAL)", size=48)
    d.node("w", "worker", 880, 280, "Invalidator\n(Debezium + consumer)")
    d.node("c2", "cache", 640, 280, "Cache")
    d.edge("app2", "db2", "① write")
    d.edge("db2", "log", "② committed\nchange", dashed=True)
    d.edge("log", "w", "③")
    d.edge("w", "c2", "④ DEL key", color=BAD)
    d.box("bn", 535, 370, 415, 50, "Reliable: every committed change triggers invalidation.", **OKBOX)
    d.write(OUT)

    # 10. Cache stampede --------------------------------------------------------------------
    d = Diagram("cache-stampede", "Cache stampede (thundering herd) and the fix", 1000, 470,
                "A hot key expires. Without protection, every request misses at once and hammers the database.")
    d.group("p", "secure", 30, 75, 455, 360, "Problem: 1,000 requests miss together")
    d.node("u", "users", 60, 200, "1,000 requests\nfor home:feed")
    d.node("c", "cache", 240, 110, "Cache\n(key just expired)")
    d.node("db", "db-down", 360, 300, "Database\noverloaded")
    d.edge("u", "c", "miss ×1000", color=BAD)
    d.edge("u", "db", "1000 identical\nqueries", color=BAD, width=3)
    d.group("f", "panel", 515, 75, 455, 360, "Fix: one request rebuilds, others wait")
    d.node("u2", "users", 545, 200, "1,000 requests")
    d.node("lock", "lock", 720, 110, "Lock / single-flight\nfor home:feed", size=48)
    d.node("db2", "db", 880, 300, "Database")
    d.node("c2", "cache", 720, 300, "Cache")
    d.edge("u2", "lock", "1 wins the lock")
    d.edge("lock", "db2", "1 query", color=GOOD)
    d.edge("db2", "c2", "SET", color=BLUE, dashed=True)
    d.edge("u2", "c2", "999 wait, then hit\n(or get stale value)", color=GOOD)
    d.write(OUT)

    # 11. Redis cluster -----------------------------------------------------------------------
    d = Diagram("redis-cluster", "Scaling a cache: Redis Cluster", 1000, 500,
                "Keys map to 16,384 hash slots: slot = CRC16(key) mod 16384. Each primary owns a range of slots and has a replica.")
    d.node("app", "app", 60, 200, "App with a\ncluster-aware client\n(knows slot → node)")
    d.group("s1", "panel", 330, 70, 630, 115, "Slots 0 – 5460")
    d.node("m1", "cache", 400, 95, "Primary 1")
    d.node("r1", "db-replica", 800, 95, "Replica 1")
    d.group("s2", "panel", 330, 200, 630, 115, "Slots 5461 – 10922")
    d.node("m2", "cache", 400, 225, "Primary 2")
    d.node("r2", "db-replica", 800, 225, "Replica 2")
    d.group("s3", "panel", 330, 330, 630, 115, "Slots 10923 – 16383")
    d.node("m3", "cache", 400, 355, "Primary 3")
    d.node("r3", "db-replica", 800, 355, "Replica 3")
    d.edge("app", "m1", dashed=True)
    d.edge("app", "m2", dashed=True)
    d.edge("app", "m3", "GET user:42\n→ slot 15880", color=HOT, width=2.2)
    for a, b in (("m1", "r1"), ("m2", "r2"), ("m3", "r3")):
        d.edge(a, b, "async replication\n(promoted on failure)", dashed=True)
    d.note(500, 480, "Add a node: move some slots to it. Memcached does the same job with consistent hashing in the client.",
           anchor="middle", color="#64748B")
    d.write(OUT)


def build(OUT):
    _build(OUT)
    import caching_basics
    caching_basics.build(OUT)
