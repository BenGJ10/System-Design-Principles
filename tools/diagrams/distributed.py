"""Diagrams for Distributed Systems/ (chapter 7)."""
from gen import Diagram

CHAPTER_DIR = "Distributed Systems"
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
CELL = dict(fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, size=12, mono=True)
CELL_WAIT = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, size=12, mono=True)
DOT_ON = dict(fill="#2563EB", stroke="#1D4ED8")
DOT_OFF = dict(fill="#E2E8F0", stroke="#CBD5E1")


def anchor(d, k, x, y, color="#94A3B8"):
    d.box(k, x - 1, y - 1, 2, 2, "", fill=color, stroke=color)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("no-reply-ambiguity", "Silence is ambiguous: four reasons for no reply", 1000, 500,
                "Over a network you can't tell a lost request, a crash, a lost reply and a slow server apart. Only the outcome differs.")
    d.box("q", 30, 80, 940, 46, "Ben's app sent \"charge ₹500\" to the payment service and heard nothing for 2 seconds. What happened?", **BLUEBOX)
    cases = [("Request lost", "server", "lost", "Nothing happened.\nSafe to send again.", OKBOX),
             ("Server crashed first", "server-down", "", "Nothing happened.\nSafe to send again.", OKBOX),
             ("Reply lost", "server", "reply", "Ben WAS charged.\nA blind retry charges\nhim twice.", BADBOX),
             ("Server is just slow", "server", "slow", "It will happen soon.\nA retry may make it\nhappen twice.", WARN)]
    for i, (title, icon, kind, text, st) in enumerate(cases):
        x = 30 + i * 242
        d.group(f"g{i}", "panel", x, 145, 215, 255, title)
        d.node(f"a{i}", "mobile", x + 18, 195, "app", size=40)
        d.node(f"s{i}", icon, x + 155, 195, "server", size=40)
        if kind == "lost":
            d.edge(f"a{i}", f"s{i}", "✕", color=BAD, dashed=True)
        elif kind == "reply":
            d.edge(f"s{i}", f"a{i}", "✕", color=BAD, dashed=True)
        elif kind == "slow":
            d.edge(f"a{i}", f"s{i}", "…", color=HOT, dashed=True)
        else:
            d.edge(f"a{i}", f"s{i}", color=BLUE)
        d.box(f"t{i}", x + 12, 290, 191, 92, text, **st)
    d.box("n", 30, 420, 940, 55, "From the app's side all four look exactly the same: silence. That's why distributed systems are built on\ntimeouts, retries and idempotency, and never assume \"no answer\" means \"didn't happen\".", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("clock-skew-lww", "Why you can't order events by wall-clock time", 1000, 480,
                "Server A's clock runs 2 seconds fast. Anna edits first, Ben edits a second later, but Anna's edit gets the later timestamp.")
    x0, ps = 260, 160  # px per second, 0..4 s

    def X(t):
        return x0 + t * ps
    d.note(30, 150, "Server A\n(clock 2 s fast)", size=12, color="#0F172A", weight="bold")
    d.note(30, 245, "Server B\n(clock correct)", size=12, color="#0F172A", weight="bold")
    d.box("la", x0, 155, 4 * ps, 2, "", fill="#CBD5E1", stroke="#CBD5E1")
    d.box("lb", x0, 250, 4 * ps, 2, "", fill="#CBD5E1", stroke="#CBD5E1")
    d.box("ea", X(1) - 95, 125, 190, 60, "Anna: title = \"Draft\"\nstamped 10:00:03", **WARN)
    d.box("eb", X(2) - 95, 220, 190, 60, "Ben: title = \"Final\"\nstamped 10:00:02", **BLUEBOX)
    d.box("ax", x0, 310, 4 * ps, 1, "", fill="#94A3B8", stroke="#94A3B8")
    for t in range(5):
        d.note(X(t), 330, f"10:00:0{t}", size=11, anchor="middle")
    d.note(X(2), 350, "real time →", size=11, color=GREY, anchor="middle")
    d.box("bad", 30, 375, 455, 85, "Last-write-wins picks the wrong one\n10:00:03 > 10:00:02, so \"Draft\" is kept and Ben's\nlater edit is silently lost.", **BADBOX)
    d.box("ok", 515, 375, 455, 85, "Don't order events by wall clocks\nUse a single leader to order writes, version numbers,\nor logical clocks (Lamport / vector clocks).", **OKBOX)
    d.write(OUT)

    d = Diagram("lamport-clocks", "Lamport clocks: counters that respect cause and effect", 1000, 480,
                "Each process keeps a counter. Messages carry it. If event a caused event b, a's number is always smaller.")
    lanes = [("P1", 130), ("P2", 230), ("P3", 330)]
    for name, y in lanes:
        d.note(40, y + 5, name, size=13, color="#0F172A", weight="bold")
        d.box("l" + name, 100, y, 860, 2, "", fill="#CBD5E1", stroke="#CBD5E1")
    ev = dict(fill="#EFF6FF", stroke="#2563EB", color="#1E3A8A", header=True, size=13)
    recv = dict(fill="#F0FDF4", stroke="#16A34A", color="#166534", header=True, size=13)
    events = [("a", 180, 130, "1", ev), ("b", 320, 130, "2", ev), ("f", 760, 130, "3", ev),
              ("c", 230, 230, "1", ev), ("r1", 450, 230, "3", recv), ("s2", 570, 230, "4", ev),
              ("e", 290, 330, "1", ev), ("r2", 700, 330, "5", recv), ("g", 850, 330, "6", ev)]
    for k, x, y, t, st in events:
        d.box(k, x - 18, y - 16, 36, 32, t, **st)
    d.edge("b", "r1", "m1 carries 2", color=BLUE)
    d.edge("s2", "r2", "m2 carries 4", color=BLUE)
    d.note(450, 280, "max(1, 2) + 1 = 3", size=11, color=GOOD, anchor="middle")
    d.note(700, 380, "max(1, 4) + 1 = 5", size=11, color=GOOD, anchor="middle")
    d.box("rules", 30, 400, 940, 60, "Rules: ① add 1 before every event  ② send your counter with every message  ③ on receiving: counter = max(mine, the message's) + 1\nP1's event 3 and P2's event 3 are concurrent: neither caused the other, and the counters alone can't tell you that (vector clocks can).", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("heartbeat-timeline", "Detecting a dead node with heartbeats and a timeout", 1000, 430,
                "Node B says \"I'm alive\" every second. If nothing arrives for 5 seconds, the others start treating B as dead.")
    x0, ps = 230, 70

    def X(t):
        return x0 + t * ps
    d.note(30, 125, "B's heartbeats", size=12, color="#0F172A", weight="bold")
    for t in range(4):
        d.box(f"h{t}", X(t) - 16, 105, 32, 30, "♥", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=13)
    d.box("crash", X(4.7) - 50, 102, 100, 36, "B crashes", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    d.note(30, 205, "What A believes", size=12, color="#0F172A", weight="bold")
    d.box("alive", X(0), 185, X(8) - X(0), 36, "B is alive", fill="#DCFCE7", stroke="#86EFAC", color="#166534", header=True, size=12)
    d.box("dead", X(8), 185, X(10) - X(8), 36, "B is dead", fill="#FEE2E2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    d.box("ax", X(0), 255, X(10) - X(0), 1, "", fill="#94A3B8", stroke="#94A3B8")
    for t in range(11):
        d.note(X(t), 275, f"{t} s", size=11, anchor="middle")
    d.note(X(5.5), 300, "last heartbeat at 3 s + 5 s timeout = declared dead at 8 s", size=11, color=HOT, anchor="middle")
    d.box("k1", 30, 330, 455, 75, "Short timeout\nFast detection, but a slow or busy node can look\ndead (a false alarm) and trigger needless failover.", **WARN)
    d.box("k2", 515, 330, 455, 75, "Long timeout\nFewer false alarms, but a really dead node keeps\nreceiving work for longer before anyone reacts.", **BLUEBOX)
    d.write(OUT)

    d = Diagram("gossip-rounds", "Gossip: news spreads like a rumour", 1000, 400,
                "Every round, each node that knows passes the news to one random node. No central server, and it reaches everyone fast.")
    for r in range(4):
        x = 30 + r * 242
        known = 2 ** r
        d.group(f"g{r}", "panel", x, 80, 215, 215, f"Round {r}: {known} of 16 know")
        gx, gy = x + 32, 120
        for i in range(16):
            cx, cy = gx + (i % 4) * 40, gy + (i // 4) * 40
            d.box(f"d{r}_{i}", cx, cy, 30, 30, "", **(DOT_ON if i < known else DOT_OFF))
    d.box("n", 30, 315, 940, 60, "Round 4: all 16 know. With N nodes it takes about log₂ N rounds: 1,000 nodes in ~10 rounds, a million in ~20.\nUsed for cluster membership and failure detection in Cassandra, Consul and Redis Cluster.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("split-brain", "Split brain: two leaders after a network partition", 1000, 500,
                "The link between two groups of nodes breaks. If both sides elect or keep a leader, both accept writes that conflict.")
    d.group("l", "secure", 30, 80, 330, 260, "Side 1: 2 of 5 nodes (minority)")
    d.node("A", "server", 70, 120, "A: old leader", size=48)
    d.node("B", "server", 230, 120, "B", size=48)
    d.node("ben", "user", 74, 270, "Ben", size=40)
    d.edge("ben", "A", "x = 1", color=BAD)
    d.box("cut", 390, 180, 140, 44, "✕ link cut", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=13)
    d.group("r", "panel", 560, 80, 410, 260, "Side 2: 3 of 5 nodes (majority)")
    d.node("C", "server", 590, 120, "C: new leader", size=48)
    d.node("D", "server", 730, 120, "D", size=48)
    d.node("E", "server", 870, 120, "E", size=48)
    d.node("anna", "user", 594, 270, "Anna", size=40)
    d.edge("anna", "C", "x = 2", color=GOOD)
    d.box("bad", 30, 365, 455, 110, "Without a majority rule\nBoth A and C accept writes. When the link\nheals, x is 1 on one side and 2 on the other,\nand someone's data is lost.", **BADBOX)
    d.box("ok", 515, 365, 455, 110, "With a majority rule (quorum)\nA leader needs acks from 3 of 5. A can only reach 2,\nso its writes fail; only the majority side makes\nprogress. Fencing tokens block A's late writes.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("raft-log-replication", "Raft log replication: committed once a majority has it", 1000, 470,
                "The leader appends each command to its log and copies it to followers. An entry is committed when 3 of the 5 servers store it.")
    entries = ["x = 3", "y = 1", "x = 5", "z = 2", "y = 7"]
    have = [("S1 (leader)", 5), ("S2", 5), ("S3", 3), ("S4", 2), ("S5", 4)]
    for r, (name, n) in enumerate(have):
        y = 110 + r * 56
        d.note(30, y + 25, name, size=12, color="#0F172A", weight="bold")
        for i in range(n):
            st = CELL_WAIT if i == 4 else CELL
            d.box(f"c{r}_{i}", 170 + i * 112, y, 102, 40, f"{i + 1}: {entries[i]}", **st)
    cx = 170 + 4 * 112 - 5
    d.box("commit", cx - 1, 98, 3, 290, "", fill=GOOD, stroke=GOOD)
    d.note(cx, 92, "commit index = 4", size=11, color=GOOD, anchor="middle", weight="bold")
    d.box("why", 745, 105, 225, 280, "Why entry 4 is committed\nS1, S2 and S5 have it: 3 of 5,\na majority. It will never be\nlost: any future leader must\nhave it to win an election.\n\nEntry 5 is only on S1 and S2,\nso it waits. S3 and S4 are\nbehind and are caught up by\nthe leader.", **INFO)
    d.box("n", 30, 405, 940, 40, "Committed entries are applied to each server's state machine in log order, so all servers end up with the same data.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("quorum-overlap", "Quorums: why R + W > N means reads see the latest write", 1000, 470,
                "Three copies of x. A write must reach 2 of them; a read asks 2 of them. Any two pairs of three share at least one copy.")
    d.node("ben", "user", 60, 120, "Ben writes v2")
    d.node("anna", "user", 60, 320, "Anna reads")
    reps = [("A", 100, "x = v2", OKBOX), ("B", 220, "x = v2", OKBOX), ("C", 340, "x = v1 (missed it)", WARN)]
    for k, y, val, st in reps:
        d.node(k, "db", 430, y, f"Replica {k}", size=48)
        d.box("v" + k, 510, y + 6, 190, 36, val, **st)
    d.edge("ben", "A", "W = 2", color=BLUE)
    d.edge("ben", "B", color=BLUE)
    d.edge("anna", "B", color=GOOD)
    d.edge("anna", "C", "R = 2", color=GOOD)
    d.box("why", 730, 95, 240, 300, "N = 3 copies\nW = 2 must confirm a write\nR = 2 are asked on a read\n\nR + W = 4 > N = 3\n\nSo the copies Anna reads\nalways include at least one\nthat got Ben's write (here B).\nShe takes the newest version:\nv2.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("g-counter", "A CRDT counter: likes counted on three replicas, merged without conflicts", 1000, 480,
                "Each replica only increases its own slot. Merging takes the maximum of each slot, and the total is the sum.")
    before = [("Replica A (Mumbai)", "A:3  B:0  C:0", "3 likes here"), ("Replica B (Frankfurt)", "A:0  B:2  C:0", "2 likes here"),
              ("Replica C (Virginia)", "A:0  B:0  C:4", "4 likes here")]
    for i, (name, vec, n) in enumerate(before):
        x = 30 + i * 320
        d.box(f"b{i}", x, 90, 300, 90, f"{name}\n{vec}\n{n}", **BLUEBOX)
        d.box(f"a{i}", x, 260, 300, 90, f"{name}\nA:3  B:2  C:4\ntotal = 9", **OKBOX)
        d.edge(f"b{i}", f"a{i}", "merge with the others" if i == 1 else "", color=GOOD)
    d.box("ok", 30, 375, 455, 80, "Any order, any number of times\nMerging is commutative, associative and idempotent,\nso every replica ends with the same answer.", **OKBOX)
    d.box("bad", 515, 375, 455, 80, "A plain number can't do this\nMerging 3, 2 and 4 by last-write-wins keeps one\nof them (say 4), not 9. Likes are lost.", **BADBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("2pc-blocking", "The weak spot of two-phase commit: a coordinator crash", 1000, 450,
                "Both participants voted YES and locked their rows. Then the coordinator died before saying COMMIT or ABORT.")
    d.node("co", "server-down", 470, 90, "Coordinator ✗\n(crashed)")
    d.node("p1", "db", 230, 250, "Orders DB\nvoted YES, rows locked")
    d.node("p2", "db", 710, 250, "Payments DB\nvoted YES, rows locked")
    d.edge("co", "p1", "① PREPARE → YES", color=GREY, dashed=True)
    d.edge("co", "p2", "① PREPARE → YES", color=GREY, dashed=True)
    d.box("q1", 30, 360, 300, 70, "Can't commit on its own\nthe other side may have voted NO", **WARN)
    d.box("q2", 350, 360, 300, 70, "Can't abort on its own\nthe coordinator may have said COMMIT", **WARN)
    d.box("q3", 670, 360, 300, 70, "So it waits, holding locks\nevery transaction needing them stalls", **BADBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("snowflake-bits", "A Snowflake ID: 64 bits that sort by time", 1000, 400,
                "Each machine builds IDs from the current time, its own machine number and a counter. No coordination needed.")
    bw = 14
    segs = [("s", 1, "0", dict(fill="#F1F5F9", stroke="#94A3B8", color="#475569", header=True, size=11)),
            ("t", 41, "timestamp: milliseconds since a chosen start date", dict(fill="#EFF6FF", stroke="#2563EB", color="#1E3A8A", header=True, size=12)),
            ("m", 10, "machine", dict(fill="#FFFBEB", stroke="#F59E0B", color="#78350F", header=True, size=12)),
            ("q", 12, "sequence", dict(fill="#F0FDF4", stroke="#16A34A", color="#166534", header=True, size=12))]
    x = 52
    for k, bits, text, st in segs:
        d.box(k, x, 100, bits * bw, 56, text, **st)
        d.note(x + bits * bw / 2, 180, f"{bits} bit{'s' if bits > 1 else ''}", size=11, anchor="middle")
        x += bits * bw
    d.note(52 + 21 * bw, 200, "~69 years of milliseconds", size=11, color=GREY, anchor="middle")
    d.note(52 + 42 * bw + 70, 200, "1,024 machines", size=11, color=GREY, anchor="middle")
    d.note(52 + 52 * bw + 84, 200, "4,096 per ms", size=11, color=GREY, anchor="middle")
    d.box("p1", 30, 240, 300, 120, "Roughly sorted by time\nNewer IDs are bigger, so \"latest\nfirst\" is an index scan, and IDs\ndon't scatter across a B-tree.", **OKBOX)
    d.box("p2", 350, 240, 300, 120, "No coordination\nEach machine generates IDs on its\nown, up to 4,096 per millisecond\n(about 4 million per second).", **OKBOX)
    d.box("p3", 670, 240, 300, 120, "Watch out for\nduplicate machine numbers, and\nthe clock moving backwards\n(refuse or wait until it catches up).", **WARN)
    d.write(OUT)
