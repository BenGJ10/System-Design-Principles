"""Beginner 'fundamentals' diagrams for Databases/ (chapter 4). Built from databases.py."""
from gen import Diagram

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
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=12)
TABLE = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, align="left", size=12)
ANCHOR = dict(fill="#64748B", stroke="#64748B")


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("anatomy-of-a-table", "What a database table looks like", 1000, 480,
                "A relational database stores each kind of thing in a table: columns are the fields, rows are the records.")
    cols = [("id", 50), ("name", 100), ("city", 100), ("joined", 120)]
    rows = [["1", "Ben", "Pune", "2024-01-03"], ["2", "Anna", "Kochi", "2024-02-11"], ["3", "Jerome", "Goa", "2024-03-20"]]
    x0, y0, rh = 330, 160, 34
    d.note(x0, 150, "users", size=13, color="#0F172A", weight="bold")
    x = x0
    for ci, (name, w) in enumerate(cols):
        d.box(f"h{ci}", x, y0 + 4, w, rh, name, fill="#E2E8F0", stroke="#94A3B8", color="#0F172A", header=True, size=12)
        for ri, row in enumerate(rows):
            pk = ci == 0
            ben = ri == 0
            fill = "#DCFCE7" if pk else ("#FEF3C7" if ben else "#FFFFFF")
            d.box(f"c{ci}{ri}", x, y0 + 4 + rh * (ri + 1), w, rh, row[ci], fill=fill, stroke="#CBD5E1",
                  color="#0F172A", mono=True, size=12)
        x += w
    d.box("aRow", x0 - 2, y0 + 4 + rh + rh // 2 - 1, 2, 2, "", **ANCHOR)
    d.box("aCol", x0 + 150 + 50 - 1, y0 + 2, 2, 2, "", **ANCHOR)
    d.box("aPk", x0 + 24, y0 + 4 + rh * 4 + 2, 2, 2, "", **ANCHOR)
    d.box("nRow", 30, 180, 230, 56, "Row = one record\none user: Ben, from Pune", **WARN)
    d.box("nCol", 610, 80, 260, 56, "Column = one field\nevery row has a city", **BLUEBOX)
    d.box("nPk", 30, 290, 250, 56, "Primary key\na unique ID for each row", **OKBOX)
    d.edge("nRow", "aRow", color="#B45309")
    d.edge("nCol", "aCol", color=BLUE)
    d.edge("nPk", "aPk", color=GOOD)
    d.box("sql", 730, 180, 240, 120, "SELECT name, city\nFROM users\nWHERE id = 1;\n\n→ Ben | Pune", **CODE)
    d.box("k1", 30, 385, 300, 70, "Table\none kind of thing: users, orders", **STEP)
    d.box("k2", 350, 385, 300, 70, "Schema\nthe rules: column names and types", **STEP)
    d.box("k3", 670, 385, 300, 70, "SQL\nthe language for asking questions", **STEP)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("acid-everyday", "ACID: four promises a database makes about a transaction", 1000, 470,
                "A transaction groups several changes into one unit: BEGIN … COMMIT (keep all) or ROLLBACK (undo all).")
    cards = [("a", "undo", "A · Atomicity", "All or nothing", "An ATM gives you cash only\nif your account is debited.\nA crash halfway undoes\nthe whole thing."),
             ("c", "shield", "C · Consistency", "Rules always hold", "A balance never drops\nbelow ₹0. Every order\nbelongs to a real customer.\nBad changes are refused."),
             ("i", "lock", "I · Isolation", "No peeking at half-done work", "Ben and Anna both try to\nbook the last seat. They\ncan't both get it, and\nneither sees a half-booking."),
             ("d", "disk", "D · Durability", "Saved means saved", "Once the database says\n\"done\", a power cut or\ncrash won't lose it. It's\nwritten safely to disk.")]
    for i, (k, icon, label, head, body) in enumerate(cards):
        x = 30 + i * 242
        d.node(k, icon, x + 85, 95, label)
        d.box(k + "b", x, 190, 215, 150, head + "\n" + body, **INFO)
    d.box("t", 30, 365, 940, 75, "Why it matters\nWithout transactions, a crash between \"take ₹500 from Ben\" and \"give ₹500 to Pavan\" makes\nmoney vanish. With them, the database guarantees both steps happen or neither does.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("full-scan-vs-index", "Finding Ben among 10 million users", 1000, 460,
                "Like a book: without an index you read every page; with the index at the back you jump straight to the right one.")
    d.group("a", "secure", 30, 75, 455, 260, "Without an index: read every row")
    d.box("rows", 50, 110, 415, 205, "row 1           Anna\nrow 2           Wilson\nrow 3           Bless\n…               (reading…)\nrow 7,312,904   Ben    ← found\n…               (still reading: Ben may\n                appear more than once)\nrow 10,000,000  Jerome", **TABLE)
    d.group("b", "panel", 515, 75, 455, 260, "With an index on name: jump straight there")
    d.box("idx", 535, 110, 205, 205, "Index (sorted)\nAnna    → row 2\nBen     → row 7,312,904\nBless   → row 3\nJerome  → row 10,000,000\nWilson  → row 2,001\n…", fill="#F0FDF4", stroke="#86EFAC", color="#166534", mono=True, header=True, align="left", size=12)
    d.box("hit", 810, 175, 145, 60, "row 7,312,904\nBen, Pune", fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, size=12)
    d.edge("idx", "hit", color=GOOD)
    d.box("av", 30, 355, 455, 75, "10,000,000 rows read\nSeconds per query, and it gets slower as the table grows.", **BADBOX)
    d.box("bv", 515, 355, 455, 75, "About 4 steps through a sorted tree\nAbout a millisecond, even with billions of rows.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("keys-and-relationships", "Keys link tables together", 1000, 490,
                "Each row has a primary key. Another table refers to it with a foreign key; that's how a relational database links facts.")
    d.box("cust", 30, 100, 300, 130, "customers\nid (PK) | name\n1       | Ben\n2       | Anna\n3       | Bless", **TABLE)
    d.box("ord", 520, 100, 450, 130, "orders\nid (PK) | customer_id (FK) | total\n901     | 1                | 1200\n902     | 1                | 450\n903     | 2                | 999", **TABLE)
    d.edge("ord", "cust", "customer_id 1 → Ben", color=PURPLE, width=2)
    d.box("pk", 30, 260, 455, 80, "Primary key (PK)\nA column whose value is unique for every row in its\nown table, like a student's roll number.", **OKBOX)
    d.box("fk", 515, 260, 455, 80, "Foreign key (FK)\nA column that holds another table's primary key.\nThe database refuses an order for customer 99 if there's none.", **BLUEBOX)
    d.box("r1", 30, 370, 300, 90, "One-to-many\none customer → many orders\n(FK on the \"many\" side)", **STEP)
    d.box("r2", 350, 370, 300, 90, "Many-to-many\norders ↔ products, through a\nlink table: order_items", **STEP)
    d.box("r3", 670, 370, 300, 90, "One-to-one\none user → one profile\n(often just extra columns)", **STEP)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("what-is-a-join", "What a JOIN does", 1000, 490,
                "A JOIN stitches rows from two tables together wherever their keys match.")
    d.box("u", 30, 95, 270, 110, "users\nid | name\n1  | Ben\n2  | Anna", **TABLE)
    d.box("o", 30, 230, 270, 130, "orders\nid  | user_id | total\n901 | 1       | 1200\n902 | 1       | 450\n903 | 2       | 999", **TABLE)
    d.box("q", 340, 160, 270, 125, "SELECT o.id, u.name, o.total\nFROM orders o\nJOIN users u\n  ON u.id = o.user_id;", **CODE)
    d.box("r", 720, 160, 250, 125, "result\nid  | name | total\n901 | Ben  | 1200\n902 | Ben  | 450\n903 | Anna | 999", fill="#F0FDF4", stroke="#86EFAC", color="#166534", mono=True, align="left", size=12)
    d.edge("u", "q", color=GREY)
    d.edge("o", "q", color=GREY)
    d.edge("q", "r", "match ids", color=GOOD)
    d.box("n", 30, 390, 940, 70, "Cheap for a few rows, costly at scale\nShowing 20 posts with names and like counts can mean joining millions of rows on every page view.\nWhen that read is very frequent, storing the answer ready-made (denormalizing) can be worth it.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("why-replicate", "Three reasons to keep copies of a database", 1000, 500,
                "Replication keeps the same data on several machines. Each copy is a replica; the one that takes writes is the primary.")
    d.group("p1", "panel", 30, 75, 300, 300, "1. Survive a crash")
    d.node("p1a", "db-down", 60, 170, "Primary ✗")
    d.node("p1b", "db-replica", 230, 170, "Replica →\nnew primary")
    d.edge("p1a", "p1b", "takes over", color=HOT, dashed=True)
    d.group("p2", "panel", 350, 75, 300, 300, "2. Spread out the reads")
    d.node("p2a", "app", 475, 110, "App", size=48)
    d.node("p2p", "db", 370, 260, "Primary", size=44)
    d.node("p2r1", "db-replica", 478, 260, "Replica", size=44)
    d.node("p2r2", "db-replica", 586, 260, "Replica", size=44)
    d.edge("p2a", "p2p", "writes", color=HOT)
    d.edge("p2a", "p2r1", color=GOOD)
    d.edge("p2a", "p2r2", "reads", color=GOOD)
    d.group("p3", "panel", 670, 75, 300, 300, "3. Be close to users")
    d.node("p3u", "user", 700, 115, "Ben (India)", size=48)
    d.node("p3r", "db-replica", 700, 265, "Replica\n(Mumbai)", size=48)
    d.node("p3p", "db", 880, 265, "Primary\n(Virginia)", size=48)
    d.edge("p3u", "p3r", "reads ~20 ms", color=GOOD)
    d.edge("p3p", "p3r", "copies", color=GREY, dashed=True)
    d.box("b1", 30, 395, 300, 80, "High availability\nIf the primary dies, a replica\nis promoted within seconds.", **OKBOX)
    d.box("b2", 350, 395, 300, 80, "Read scaling\nMost apps read far more than they\nwrite; replicas share the reads.", **OKBOX)
    d.box("b3", 670, 395, 300, 80, "Lower latency\nA nearby copy answers reads\nwithout crossing the world.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("partition-vs-shard", "Partitioning vs sharding: where the pieces live", 1000, 470,
                "Both split a big table into pieces. Partitioning keeps them on one database server; sharding spreads them over several.")
    d.group("a", "panel", 30, 75, 300, 245, "One big table")
    d.node("ad", "db", 152, 115, "one database", size=52)
    d.box("at", 50, 225, 260, 50, "orders: 2 billion rows", fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, size=12)
    d.group("b", "panel", 350, 75, 300, 245, "Partitioning")
    d.node("bd", "db", 472, 115, "one database server", size=52)
    for i, m in enumerate(["Jan", "Feb", "Mar"]):
        d.box(f"bp{i}", 370 + i * 90, 225, 80, 50, f"orders\n{m}", fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, size=11)
    d.group("c", "panel", 670, 75, 300, 245, "Sharding")
    for i, (lab, rng) in enumerate([("Shard 1", "A–H"), ("Shard 2", "I–P"), ("Shard 3", "Q–Z")]):
        d.node(f"cs{i}", "db", 690 + i * 98, 140, f"{lab}\nusers {rng}", size=48)
    d.box("av", 30, 340, 300, 100, "Simple, until it isn't\nQueries, index updates and\nbackups slow down as the\ntable keeps growing.", **WARN)
    d.box("bv", 350, 340, 300, 100, "Smaller pieces, same machine\nA query for March reads only\nMarch. Still limited by one\nserver's CPU, disk and memory.", **BLUEBOX)
    d.box("cv", 670, 340, 300, 100, "More machines, more capacity\nWrites and storage scale out.\nQueries across shards and\nrebalancing get harder.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("one-db-limits", "When one database server isn't enough", 1000, 510,
                "Replicas help with reads, but every write still lands on one primary. Sharding splits the data so writes are shared too.")
    d.group("a", "secure", 30, 75, 390, 330, "One database: hitting its limits")
    d.node("ad", "db", 197, 110, "orders database")
    d.box("a1", 55, 215, 340, 42, "CPU: 95% busy at peak", **BADBOX)
    d.box("a2", 55, 268, 340, 42, "Disk: 9.6 of 10 TB used", **BADBOX)
    d.box("a3", 55, 321, 340, 60, "Writes: 25,000/s arriving,\nit handles about 20,000/s", **BADBOX)
    d.group("b", "panel", 450, 75, 520, 330, "Sharded: three databases, each with about a third")
    d.node("br", "router-svc", 490, 205, "Router\nwhich shard?")
    shards = [("Shard 1", "Ben, Bless, …", 95), ("Shard 2", "Anna, Allen, …", 205), ("Shard 3", "Jerome, Wilson, …", 315)]
    for i, (n, who, y) in enumerate(shards):
        d.node(f"bs{i}", "db", 800, y, f"{n}: {who}", size=44)
        d.edge("br", f"bs{i}", color=GOOD)
    d.note(640, 190, "shard = hash(user_id) % 3", size=11, color=GREY, anchor="middle")
    d.box("n", 30, 425, 940, 60, "The catch\nEvery query should include the shard key (here user_id), or it has to ask all three shards and merge the answers.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("federated-query", "After federation, the app does the join", 1000, 510,
                "\"Show Ben's orders with product names\": one SQL query before, two calls and some code after.")
    d.group("a", "panel", 30, 75, 455, 330, "One database: one query")
    d.node("aa", "app", 60, 140, "App")
    d.node("ad", "db", 360, 140, "One database\n(orders + products)")
    d.edge("aa", "ad", "1 query with a JOIN", color=BLUE)
    d.box("aq", 50, 265, 415, 115, "SELECT o.id, p.name\nFROM orders o\nJOIN products p ON p.id = o.product_id\nWHERE o.user_id = 1;  -- Ben", **CODE)
    d.group("b", "panel", 515, 75, 455, 330, "Federated: one database per area")
    d.node("ba", "app", 545, 200, "App")
    d.node("bo", "db", 870, 110, "Orders DB")
    d.node("bp", "db", 870, 270, "Products DB")
    d.edge("ba", "bo", "① Ben's orders → products 7, 9", color=BLUE)
    d.edge("ba", "bp", "② names of 7 and 9", color=BLUE)
    d.box("bc", 535, 340, 300, 45, "③ the app matches them up in code", **BLUEBOX)
    d.box("av", 30, 425, 455, 60, "Easy to query, but one database carries every\nteam's load and every team's schema changes.", **WARN)
    d.box("bv", 515, 425, 455, 60, "Smaller, independent databases, but no JOINs\nor transactions across them.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("storage-analogies", "Block, file and object storage in everyday terms", 1000, 470,
                "Three ways to store bytes. They differ in how you address the data and how many machines can use it at once.")
    items = [("a", "disk", "Block storage", "An empty hard drive", "The server formats it and\nbuilds its own file system.\nAttached to one server.\nFastest.\n\nUse: database files, boot disks\ne.g. AWS EBS", BLUEBOX),
             ("b", "folder", "File storage", "A shared filing cabinet", "Folders and paths such as\n/reports/2026/q1.pdf.\nMany servers can open it\nat the same time.\n\nUse: shared files for older apps\ne.g. AWS EFS, NFS", WARN),
             ("c", "bucket", "Object storage", "A coat check", "Hand in a file, get a key;\nfetch it with the key over\nHTTP. Huge, cheap, whole\nfiles only (no editing).\n\nUse: images, videos, backups\ne.g. Amazon S3", OKBOX)]
    for i, (k, icon, title, head, body, style) in enumerate(items):
        x = 30 + i * 320
        d.node(k, icon, x + 122, 90, title)
        d.box(k + "b", x, 185, 300, 255, head + "\n" + body, **style)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("access-patterns-first", "Start from the questions your app asks", 1000, 500,
                "Write down the most frequent reads and writes first. The questions pick the database, not the other way round.")
    pairs = [("\"Get session 9f2c by its ID\", millions of times a second", "Key-value store\nRedis, DynamoDB"),
             ("\"Place Ben's order\": stock, payment and order change together", "Relational (SQL)\nPostgreSQL, MySQL"),
             ("\"Which friends of Ben's friends also like cricket?\"", "Graph database\nNeo4j, Neptune"),
             ("\"Search products for 'blutooth hedphones'\" (typos and all)", "Search engine\nElasticsearch, OpenSearch"),
             ("\"CPU usage every second; show the last 24 hours\"", "Time-series database\nInfluxDB, TimescaleDB")]
    for i, (q, a) in enumerate(pairs):
        y = 90 + i * 78
        d.box(f"q{i}", 30, y, 520, 58, q, fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", align="left", size=12)
        d.box(f"a{i}", 650, y, 320, 58, a, **OKBOX)
        d.edge(f"q{i}", f"a{i}", color=GOOD)
    d.write(OUT)


def extras(OUT):
    # ---------------------------------------------------------------- inverted index
    d = Diagram("inverted-index", "An inverted index: from words to documents", 1000, 500,
                "Like the index at the back of a book, it lists every word and where it appears, so search never scans every document.")
    docs = [("1", "Wireless Bluetooth Headphones"), ("2", "Wired Headphones with Mic"), ("3", "Bluetooth Wireless Speaker")]
    for i, (n, t) in enumerate(docs):
        d.box(f"d{i}", 30, 100 + i * 70, 300, 52, f"doc {n}\n{t}", fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, align="left", size=12)
    d.box("tok", 370, 160, 170, 70, "tokenize\nlowercase, split,\ndrop \"with\"", **STEP)
    for i in range(3):
        d.edge(f"d{i}", "tok", color=GREY)
    d.box("idx", 580, 95, 390, 200, "term         →  documents\nbluetooth    →  1, 3\nheadphones   →  1, 2\nmic          →  2\nspeaker      →  3\nwired        →  2\nwireless     →  1, 3", **CODE)
    d.edge("tok", "idx", color=BLUE)
    d.box("q", 30, 330, 940, 70, "Search: \"wireless headphones\"\nwireless → {1, 3}   headphones → {1, 2}   both → {1}. Doc 1 ranks first; docs 2 and 3 can follow as partial matches.\nRanking (BM25) favours rare words and short fields: \"mic\" counts for more than a word in every product.", **OKBOX)
    d.box("n", 30, 415, 940, 60, "Real engines also stem words (\"headphone\" = \"headphones\"), handle typos with fuzzy matching, and shard the\nindex by document across many nodes, each search asking every shard and merging the top results.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- geohash and quadtree
    d = Diagram("geohash-quadtree", "Two ways to index locations: geohash and quadtree", 1000, 540,
                "Both turn \"what's near this point?\" into a lookup of a few grid cells instead of measuring the distance to every place.")
    d.group("a", "panel", 30, 75, 455, 345, "Geohash: nested cells, longer code = smaller cell")
    sizes = [("u", 50, 110, 290), ("u4", 195, 255, 145), ("u4p", 267, 327, 73), ("u4pr", 303, 363, 37)]
    fills = ["#EFF6FF", "#DBEAFE", "#BFDBFE", "#93C5FD"]
    for i, (code, x, y, s) in enumerate(sizes):
        d.box(f"g{i}", x, y, s, s, "", fill=fills[i], stroke="#2563EB")
        if s > 60:
            d.note(x + 8, y + 18, code, size=12, color="#1E3A8A", weight="bold")
    d.box("pt", 318, 378, 8, 8, "", fill=BAD, stroke=BAD)
    d.box("ga", 355, 110, 115, 290, "A point's code:\nu4pruy…\n\nEach extra\ncharacter\nzooms in.\n\nPlaces that\nshare a\nprefix are\nclose by.", **INFO)
    d.group("b", "panel", 515, 75, 455, 345, "Quadtree: split only where it's busy")
    x0, y0, S = 540, 110, 290
    d.box("q0", x0, y0, S, S, "", fill="#FFFFFF", stroke="#94A3B8")
    for (dx, dy) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        d.box(f"q1{dx}{dy}", x0 + dx * S / 2, y0 + dy * S / 2, S / 2, S / 2, "", fill="#FFFFFF", stroke="#94A3B8")
    for (dx, dy) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        d.box(f"q2{dx}{dy}", x0 + dx * S / 4, y0 + dy * S / 4, S / 4, S / 4, "", fill="#FEF3C7", stroke="#F59E0B")
    for (dx, dy) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        d.box(f"q3{dx}{dy}", x0 + S / 4 + dx * S / 8, y0 + S / 4 + dy * S / 8, S / 8, S / 8, "", fill="#FDE68A", stroke="#F59E0B")
    pts = [(12, 15), (40, 22), (25, 50), (55, 60), (90, 30), (110, 55), (80, 90), (95, 100), (78, 82), (120, 120), (100, 115), (60, 110), (200, 60), (240, 220), (60, 230)]
    for i, (px, py) in enumerate(pts):
        d.box(f"p{i}", x0 + px, y0 + py, 7, 7, "", fill=BAD, stroke=BAD)
    d.box("qa", 845, 110, 115, 290, "Each cell holds\nat most a few\nplaces; a full\ncell splits into\nfour.\n\nBusy city\ncentres get\ntiny cells;\nempty areas\nstay large.", **INFO)
    d.box("k1", 30, 440, 455, 75, "Simple: store the code as an indexed string column and\nquery by prefix (WHERE geohash LIKE 'u4pr%'), plus the\n8 neighbouring cells to cover edges.", **BLUEBOX)
    d.box("k2", 515, 440, 455, 75, "Adapts to density: good when places cluster unevenly.\nUsually kept in memory and rebuilt periodically.\nGoogle's S2 and Uber's H3 are similar ideas.", **WARN)
    d.write(OUT)
