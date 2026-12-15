"""Diagrams for Databases/ (chapter 4)."""
import math

from gen import Diagram

CHAPTER_DIR = "Databases"
HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
TABLE = dict(fill="#FFFFFF", stroke="#94A3B8", header=True, mono=True, align="left", size=11)
KEYCOL = dict(fill="#F5F3FF", stroke="#A78BFA", header=True, mono=True, align="left", size=11)
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=11)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=11)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=11)


def _build(OUT):
    # 1. Data models ----------------------------------------------------------------
    d = Diagram("data-models", "The same idea stored five ways", 1000, 700,
                "Each database family organises data differently, and that decides which queries are easy.")
    d.group("rel", "panel", 30, 75, 440, 290, "Relational (SQL): tables + joins")
    d.box("users", 50, 110, 190, 105, "users\nid | name  | city\n1  | Ben   | Pune\n2  | Pavan | Delhi", **TABLE)
    d.box("orders", 260, 225, 190, 105, "orders\nid  | user_id | total\n901 | 1       | 1200\n902 | 1       | 450", **TABLE)
    d.edge("orders", "users", "foreign key", points=[(355, 245)], color="#7C3AED")
    d.group("kv", "panel", 490, 75, 480, 135, "Key-value: look up by key")
    d.box("kv1", 510, 110, 440, 85, "key → value\nsession:8f2a     → {user_id: 1, cart: [7, 9]}\nrate:49.36.10.7  → 17", **TABLE)
    d.group("doc", "panel", 490, 230, 480, 135, "Document: nested JSON per record")
    d.box("doc1", 510, 262, 440, 90, '{ "_id": 1, "name": "Ben", "city": "Pune",\n  "orders": [ {"id": 901, "total": 1200},\n              {"id": 902, "total": 450} ] }',
          fill="#FFFFFF", stroke="#94A3B8", mono=True, align="left", size=11)
    d.group("wc", "panel", 30, 385, 470, 285, "Wide-column: rows with many, sparse columns")
    d.box("wc1", 50, 420, 430, 130, "row key | event columns (sorted by time) …\nuser:1  | 09:00 login | 09:02 view#7 | 09:05 buy#7\nuser:2  | 11:30 login\nuser:3  | 08:10 view#2 | 08:11 view#9",
          **TABLE)
    d.note(265, 585, "Billions of rows; fast writes; query by row key (+ range)", anchor="middle", color="#475569")
    d.note(265, 605, "Cassandra, HBase, Bigtable, ScyllaDB", anchor="middle", color="#64748B")
    d.group("gr", "panel", 520, 385, 450, 285, "Graph: nodes + relationships")
    d.box("ga", 560, 430, 100, 40, "Ben", fill="#EEF2FF", stroke="#818CF8", header=True)
    d.box("gb", 800, 430, 100, 40, "Pavan", fill="#EEF2FF", stroke="#818CF8", header=True)
    d.box("gc", 560, 560, 100, 40, "Anna", fill="#EEF2FF", stroke="#818CF8", header=True)
    d.box("gp", 800, 560, 120, 40, "Product #7", fill="#ECFEFF", stroke="#67E8F9", header=True)
    d.edge("ga", "gb", "FOLLOWS")
    d.edge("gb", "gp", "BOUGHT")
    d.edge("gc", "ga", "FRIEND_OF", both=True)
    d.edge("gc", "gp", "VIEWED", dashed=True)
    d.note(745, 640, "\"friends of friends who bought X\": Neo4j, Neptune", anchor="middle", color="#64748B")
    d.write(OUT)

    # 2. A transaction ---------------------------------------------------------------
    d = Diagram("acid-transfer", "A transaction: all steps happen, or none do", 1000, 440,
                "Transfer ₹500 from Ben to Pavan. A crash halfway must not lose or create money.")
    d.box("begin", 40, 180, 110, 50, "BEGIN", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box("debit", 200, 170, 200, 70, "UPDATE accounts\nSET balance = balance − 500\nWHERE id = 'Ben'", fill="#FFFFFF", stroke="#94A3B8", mono=True, size=10)
    d.box("credit", 450, 170, 200, 70, "UPDATE accounts\nSET balance = balance + 500\nWHERE id = 'Pavan'", fill="#FFFFFF", stroke="#94A3B8", mono=True, size=10)
    d.box("commit", 720, 90, 240, 70, "COMMIT\nboth changes become permanent\nand visible together", **OKBOX)
    d.box("rollback", 720, 270, 240, 70, "ROLLBACK (or crash)\nneither change happened;\nBen still has his ₹500", **BADBOX)
    d.edge("begin", "debit")
    d.edge("debit", "credit")
    d.edge("credit", "commit", "all OK", color=GOOD)
    d.edge("credit", "rollback", "error / crash", color=BAD, dashed=True)
    d.box("acid", 40, 290, 610, 110, "ACID\nAtomic: all or nothing    Consistent: rules (balance ≥ 0) always hold\nIsolated: concurrent transfers don't see each other's half-done work\nDurable: once COMMIT returns, it survives a power cut (write-ahead log)",
          fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=11)
    d.write(OUT)

    # 3. B-tree index -----------------------------------------------------------------
    d = Diagram("btree-index", "How an index finds a row without scanning the table", 1000, 560,
                "A B-tree index on users(email): a few hops from root to leaf instead of reading millions of rows.")
    d.box("root", 400, 80, 200, 44, "[ g…  |  p… ]", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", mono=True, header=True)
    d.box("i1", 120, 190, 200, 44, "[ b…  |  d… ]", fill="#F5F3FF", stroke="#A78BFA", mono=True)
    d.box("i2", 400, 190, 200, 44, "[ i…  |  m… ]", fill="#F5F3FF", stroke="#A78BFA", mono=True)
    d.box("i3", 680, 190, 200, 44, "[ r…  |  t… ]", fill="#F5F3FF", stroke="#A78BFA", mono=True)
    d.box("l1", 330, 300, 160, 70, "leaf\njerome@… → row 17\nkiran@… → row 812", fill="#FFFFFF", stroke="#94A3B8", mono=True, header=True, size=11)
    d.box("l2", 510, 300, 160, 70, "leaf\nkunal@… → row 4\nlena@…  → row 93", fill="#FFFFFF", stroke="#94A3B8", mono=True, header=True, size=11)
    d.box("table", 330, 430, 340, 90, "users table (heap)\nrow 17:  jerome@x.com | Jerome | Pune\nrow 812: kiran@y.com  | Kiran  | Goa", **TABLE)
    d.edge("root", "i2", "g ≤ 'jerome' < p", color=HOT, width=2.2)
    d.edge("root", "i1", arrow=False, color="#CBD5E1")
    d.edge("root", "i3", arrow=False, color="#CBD5E1")
    d.edge("i2", "l1", "i ≤ 'jerome' < m", color=HOT, width=2.2)
    d.edge("i2", "l2", arrow=False, color="#CBD5E1")
    d.edge("l1", "table", "row 17", color=HOT, width=2.2)
    d.box("q", 40, 400, 260, 120, "WHERE email = 'jerome@x.com'\n\nWith index: ~3–4 page reads\nWithout: full table scan of\nevery row (millions)", **WARN)
    d.box("cost", 700, 400, 270, 120, "The price of an index\n• extra storage\n• every INSERT/UPDATE/DELETE\n  must also update the index\n• index only what you query", **WARN)
    d.write(OUT)

    # 4. Normalization ----------------------------------------------------------------
    d = Diagram("normalization", "Normalization: split repeated data into its own tables", 1000, 560,
                "Before: customer and product details repeat on every order row. After: each fact is stored once.")
    d.box("flat", 30, 90, 940, 120, "orders_flat  (not normalized)\norder_id | customer_name | customer_email | product   | price | qty\n901      | Ben           | ben@x.com      | Keyboard  | 1200  | 1\n902      | Ben           | ben@x.com      | Mouse     | 450   | 2\n903      | Pavan         | pavan@y.com    | Keyboard  | 1200  | 1",
          **TABLE)
    d.note(500, 232, "Ben's email is stored twice: change it in one row and forget the other → inconsistent data (update anomaly)",
           anchor="middle", color="#B91C1C")
    d.box("cust", 30, 290, 220, 90, "customers\nid | name  | email\n1  | Ben   | ben@x.com\n2  | Pavan | pavan@y.com", **TABLE)
    d.box("ord", 300, 290, 200, 90, "orders\nid  | customer_id\n901 | 1\n902 | 1", **TABLE)
    d.box("item", 550, 290, 200, 90, "order_items\norder_id | product_id | qty\n901      | 7          | 1\n902      | 8          | 2", **TABLE)
    d.box("prod", 790, 290, 180, 90, "products\nid | name     | price\n7  | Keyboard | 1200\n8  | Mouse    | 450", **TABLE)
    d.edge("ord", "cust", color="#7C3AED")
    d.edge("item", "ord", color="#7C3AED")
    d.edge("item", "prod", color="#7C3AED")
    d.note(500, 400, "Arrows are foreign keys: orders.customer_id → customers.id, order_items → orders and products",
           anchor="middle", color="#6D28D9")
    d.box("trade", 30, 420, 940, 100, "Trade-off\n✔ each fact stored once → no anomalies, smaller writes, integrity enforced by foreign keys\n✘ reading a full order now needs JOINs across 4 tables (see Denormalization for when to undo some of this)",
          fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
    d.write(OUT)

    # 5. Denormalization ---------------------------------------------------------------
    d = Diagram("denormalization", "Denormalization: copy data to make hot reads cheap", 1000, 470,
                "Showing a feed of 20 posts with author names and like counts.")
    d.group("n", "panel", 30, 75, 455, 360, "Normalized: join and count on every read")
    d.box("posts", 50, 110, 190, 70, "posts\nid | author_id | text", **TABLE)
    d.box("usr", 270, 110, 195, 70, "users\nid | name | avatar", **TABLE)
    d.box("likes", 160, 230, 190, 70, "likes\npost_id | user_id", **TABLE)
    d.edge("posts", "usr", "JOIN")
    d.edge("likes", "posts", "COUNT(*)")
    d.box("nq", 50, 330, 415, 80, "20 posts → JOIN users + COUNT likes per post\nslow at millions of likes; heavy on every page view", **BADBOX)
    d.group("dn", "panel", 515, 75, 455, 360, "Denormalized: answer stored ready to read")
    d.box("posts2", 535, 110, 415, 90, "posts\nid | author_id | author_name | author_avatar\n   | text      | like_count", **TABLE)
    d.box("dq", 535, 230, 415, 80, "20 posts → one simple query on one table\nfast reads; no joins", **OKBOX)
    d.box("dc", 535, 330, 415, 80, "Cost: writes do more work\nrename a user → update all their posts; like → increment counter",
          **WARN)
    d.write(OUT)

    # 6. Replication -----------------------------------------------------------------
    d = Diagram("replication", "Leader–follower (primary–replica) replication", 1000, 510,
                "All writes go to the primary; changes stream to replicas, which serve reads.")
    d.node("app", "app", 60, 200, "Application")
    d.node("p", "db", 360, 200, "Primary (leader)\nreads + writes", size=64)
    d.node("r1", "db-replica", 700, 80, "Replica 1\nread-only")
    d.node("r2", "db-replica", 700, 240, "Replica 2\nread-only")
    d.node("r3", "db-replica", 364, 360, "Standby (sync,\nother AZ)")
    d.edge("app", "p", "writes", color=HOT, width=2.2)
    d.edge("p", "r1", "async\n(lag: ms–s)", dashed=True)
    d.edge("p", "r2", "async", dashed=True)
    d.edge("p", "r3", "sync", color="#7C3AED")
    d.edge("app", "r1", "reads", color="#0891B2", points=[(150, 108)])
    d.edge("app", "r2", "reads", color="#0891B2", points=[(88, 480), (600, 480)])
    d.box("lag", 780, 330, 190, 100, "Replication lag\nA read from a replica\nright after a write may\nreturn old data.", **WARN)
    d.write(OUT)

    # 7. Replication topologies ----------------------------------------------------------
    d = Diagram("replication-topologies", "Three ways to replicate", 1000, 440,
                "Who is allowed to accept writes decides how conflicts and failover work.")
    d.group("t1", "panel", 30, 75, 300, 330, "Single leader")
    d.node("a", "db", 152, 110, "Leader (writes)")
    d.node("b", "db-replica", 70, 280, "Follower")
    d.node("c", "db-replica", 235, 280, "Follower")
    d.edge("a", "b")
    d.edge("a", "c")
    d.group("t2", "panel", 350, 75, 300, 330, "Multi-leader")
    d.node("m1", "db", 390, 190, "Leader\n(Mumbai)")
    d.node("m2", "db", 555, 190, "Leader\n(Frankfurt)")
    d.edge("m1", "m2", "both accept writes\n→ conflicts!", both=True, color=HOT)
    d.group("t3", "panel", 670, 75, 300, 330, "Leaderless (quorum)")
    d.node("cl", "app", 792, 105, "Client writes to\nW of N replicas")
    d.node("n1", "db-replica", 700, 280, "Node 1")
    d.node("n2", "db-replica", 792, 280, "Node 2")
    d.node("n3", "db-replica", 884, 280, "Node 3")
    d.edge("cl", "n1")
    d.edge("cl", "n2")
    d.edge("cl", "n3", dashed=True)
    d.note(180, 395, "PostgreSQL, MySQL, MongoDB", anchor="middle", color="#64748B")
    d.note(500, 395, "Multi-region apps, offline clients", anchor="middle", color="#64748B")
    d.note(820, 395, "Cassandra, DynamoDB, Riak", anchor="middle", color="#64748B")
    d.write(OUT)

    # 8. Partitioning ------------------------------------------------------------------
    d = Diagram("partitioning", "Partitioning one big table (inside one database)", 1000, 470,
                "Horizontal splits rows; vertical splits columns. Queries that filter on the partition key touch less data.")
    d.group("h", "panel", 30, 75, 455, 360, "Horizontal (by rows): range on created_at")
    d.box("big", 50, 110, 415, 50, "orders  (2 billion rows)", fill="#F1F5F9", stroke="#94A3B8", header=True)
    d.box("p1", 50, 210, 125, 60, "orders_2026_01\nJan rows", **TABLE)
    d.box("p2", 195, 210, 125, 60, "orders_2026_02\nFeb rows", **TABLE)
    d.box("p3", 340, 210, 125, 60, "orders_2026_03\nMar rows", **TABLE)
    for x in ("p1", "p2", "p3"):
        d.edge("big", x)
    d.box("hq", 50, 300, 415, 105, "WHERE created_at >= '2026-03-01'\n→ reads only orders_2026_03 (partition pruning)\nDrop old data instantly: DROP the oldest partition", **OKBOX)
    d.group("v", "panel", 515, 75, 455, 360, "Vertical (by columns)")
    d.box("wide", 535, 110, 415, 50, "users: id | name | email | bio | avatar_blob | settings_json", fill="#F1F5F9", stroke="#94A3B8", mono=True, size=10)
    d.box("v1", 535, 210, 190, 70, "users_core\nid | name | email\n(hot, small)", **TABLE)
    d.box("v2", 760, 210, 190, 70, "users_profile\nid | bio | avatar | settings\n(cold, large)", **TABLE)
    d.edge("wide", "v1")
    d.edge("wide", "v2")
    d.box("vq", 535, 300, 415, 105, "Login and listings read only the small hot columns,\nso more rows fit in memory.\nThe large rarely-read columns are fetched only when needed.", **OKBOX)
    d.write(OUT)

    # 9. Sharding -----------------------------------------------------------------------
    d = Diagram("sharding", "Sharding: split data across several database servers", 1000, 500,
                "Each shard is a separate database holding a slice of the rows. A router sends each query to the right shard.")
    d.node("app", "app", 50, 200, "Application")
    d.node("router", "router-svc", 270, 200, "Shard router\nshard = f(user_id)")
    d.group("s1", "panel", 450, 70, 510, 115, "Shard 1: user_id 1 – 1M")
    d.node("d1", "db", 520, 95, "Primary")
    d.node("d1r", "db-replica", 800, 95, "Replica")
    d.group("s2", "panel", 450, 200, 510, 115, "Shard 2: user_id 1M – 2M")
    d.node("d2", "db", 520, 225, "Primary")
    d.node("d2r", "db-replica", 800, 225, "Replica")
    d.group("s3", "panel", 450, 330, 510, 115, "Shard 3: user_id 2M – 3M")
    d.node("d3", "db", 520, 355, "Primary")
    d.node("d3r", "db-replica", 800, 355, "Replica")
    d.edge("app", "router", "user_id = 1,450,210")
    d.edge("router", "d1", dashed=True)
    d.edge("router", "d2", "→ shard 2", color=HOT, width=2.2)
    d.edge("router", "d3", dashed=True)
    for a, b in (("d1", "d1r"), ("d2", "d2r"), ("d3", "d3r")):
        d.edge(a, b, "replicate", dashed=True)
    d.note(500, 480, "The router can be app code, a proxy (Vitess, Citus), or built into the database (MongoDB, Cassandra, DynamoDB).",
           anchor="middle", color="#64748B")
    d.write(OUT)

    # 10. Consistent hashing ring ---------------------------------------------------------
    d = Diagram("consistent-hashing", "Consistent hashing: adding a server moves only nearby keys", 1000, 620,
                "Servers and keys are hashed onto a ring. Each key belongs to the first server clockwise from it.")
    cx, cy, r = 360, 340, 210
    d.ring(cx, cy, r)

    def at(deg, rr=r):
        a = math.radians(deg - 90)
        return cx + rr * math.cos(a), cy + rr * math.sin(a)

    for nid, deg, label, icon in (("A", 20, "Server A", "server"), ("B", 140, "Server B", "server"),
                                  ("C", 250, "Server C", "server"), ("D", 330, "D (new)", "app")):
        x, y = at(deg)
        d.node(nid, icon, x - 26, y - 26, label, size=52)
    for kid, deg, owner in (("k1", 70, "B"), ("k2", 115, "B"), ("k3", 200, "C"), ("k4", 272, "D"), ("k5", 298, "D"), ("k6", 355, "A")):
        x, y = at(deg)
        moved = owner == "D"
        d.box(kid, x - 36, y - 13, 72, 26, f"{kid} → {owner}", fill="#FFF7ED" if moved else "#F8FAFC",
              stroke="#FB923C" if moved else "#CBD5E1", color="#9A3412" if moved else "#334155", header=moved, size=11)
        if moved:
            d.edge(kid, owner, color=HOT, width=2)
    d.note(cx, cy - 6, "clockwise ↻", anchor="middle", color="#94A3B8", size=13)
    d.note(cx, cy + 14, "hash space 0 … 2³²", anchor="middle", color="#94A3B8")
    d.box("ex", 640, 120, 330, 170, "Example\nk1, k2 → Server B (next clockwise)\nk3 → Server C\nk6 → Server A\nWhen Server D is added at 330°, only\nk4 and k5 (between C and D) move.\nEverything else stays put.",
          fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
    d.box("vn", 640, 320, 330, 130, "Virtual nodes\nEach server is placed at many points\n(e.g. 100–200) on the ring, so load\nstays even and a failed server's keys\nspread across all the others.", **WARN)
    d.box("cmp", 640, 480, 330, 80, "hash(key) % N: adding 1 server to 4\nmoves ~80% of keys. Ring: ~20%.", **OKBOX)
    d.write(OUT)

    # 11. Federation -------------------------------------------------------------------
    d = Diagram("federation", "Federation: one database per business area", 1000, 420,
                "Split by feature instead of by rows. Each database is smaller, busier for one job, and scales on its own.")
    d.node("app", "app", 60, 170, "Application\n(or services)")
    d.node("u", "db", 420, 70, "Users DB")
    d.node("p", "db", 420, 190, "Products DB")
    d.node("o", "db", 420, 310, "Orders DB")
    d.edge("app", "u", "accounts, profiles")
    d.edge("app", "p", "catalogue")
    d.edge("app", "o", "orders, payments")
    d.box("pro", 600, 80, 370, 110, "Gains\n• less read/write traffic per database\n• smaller data → more of it fits in memory\n• each team/store tuned or scaled separately", **OKBOX)
    d.box("con", 600, 220, 370, 120, "Costs\n• no JOINs across databases (do it in the app)\n• no single transaction across them\n• app must know which DB holds what", **BADBOX)
    d.write(OUT)

    # 12. Storage types -----------------------------------------------------------------
    d = Diagram("storage-types", "Block, file and object storage", 1000, 470,
                "Three ways to store bytes, each with a different interface and sweet spot.")
    d.group("blk", "panel", 30, 75, 300, 360, "Block storage")
    d.node("vm", "vm", 152, 110, "One server (VM)")
    d.node("vol", "disk", 152, 270, "Volume\n(AWS EBS, persistent disk)")
    d.edge("vm", "vol", "raw disk blocks,\nformatted by the OS")
    d.note(180, 410, "Databases, boot disks: lowest latency", anchor="middle", color="#64748B")
    d.group("fil", "panel", 350, 75, 300, 360, "File storage")
    d.node("f1", "server", 390, 110, "Server 1")
    d.node("f2", "server", 555, 110, "Server 2")
    d.node("nfs", "folder", 472, 270, "Shared file system\n(NFS, AWS EFS)")
    d.edge("f1", "nfs", "/shared/…")
    d.edge("f2", "nfs")
    d.note(500, 410, "Shared folders: CMS uploads, legacy apps", anchor="middle", color="#64748B")
    d.group("obj", "panel", 670, 75, 300, 360, "Object storage")
    d.node("o1", "app", 710, 110, "Apps")
    d.node("o2", "browser", 875, 110, "Browsers / CDN")
    d.node("s3", "bucket", 792, 270, "Bucket of objects\n(AWS S3, GCS, Azure Blob)")
    d.edge("o1", "s3", "HTTP PUT/GET\nby key")
    d.edge("o2", "s3", dashed=True)
    d.note(820, 410, "Images, video, backups, logs: cheap, huge", anchor="middle", color="#64748B")
    d.write(OUT)

    # 13. Polyglot persistence -----------------------------------------------------------
    d = Diagram("polyglot-persistence", "Polyglot persistence: each job gets the right store", 1000, 520,
                "An e-commerce system rarely uses just one database.")
    d.node("app", "app", 70, 220, "E-commerce\nservices", size=64)
    stores = [
        ("pg", "db", 480, 60, "PostgreSQL", "orders, payments: ACID transactions"),
        ("redis", "cache", 480, 150, "Redis", "sessions, carts, hot cache"),
        ("es", "analytics", 480, 240, "Elasticsearch / OpenSearch", "product search, filters"),
        ("s3", "bucket", 480, 330, "Object storage (S3)", "product images, invoices"),
        ("cas", "db-replica", 480, 420, "Cassandra / DynamoDB", "activity events, huge write volume"),
    ]
    for sid, icon, x, y, name, use in stores:
        d.node(sid, icon, x, y, "", size=48)
        d.note(x + 70, y + 20, name, color="#0F172A", weight="bold")
        d.note(x + 70, y + 38, use, color="#475569")
        d.edge("app", sid)
    d.write(OUT)


def build(OUT):
    _build(OUT)
    import databases_basics
    databases_basics.build(OUT)
    databases_basics.extras(OUT)
