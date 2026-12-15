"""Beginner 'fundamentals' diagrams for Messaging and Processing/ (chapter 6). Built from messaging.py."""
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
CHIP = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, size=11)
DOT = dict(fill="#94A3B8", stroke="#94A3B8")


def anchor(d, k, x, y, color="#94A3B8"):
    d.box(k, x - 1, y - 1, 2, 2, "", fill=color, stroke=color)


def lifeline(d, k, label, x, top, bottom, style=None):
    style = style or dict(fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box(k, x - 70, top, 140, 36, label, **style)
    anchor(d, k + "e", x, bottom)
    d.edge(k, k + "e", arrow=False, dashed=True, color="#CBD5E1")


def msg(d, k, x1, x2, y, label, color):
    anchor(d, k + "a", x1, y, color)
    anchor(d, k + "b", x2, y, color)
    d.edge(k + "a", k + "b", label, color=color)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("ticket-rail", "A message queue is a restaurant's ticket rail", 1000, 480,
                "The waiter pins the order and goes back to customers. Cooks take tickets when they're free. Nobody waits for anybody.")
    d.node("w", "user", 70, 160, "Waiter")
    d.group("rail", "panel", 290, 110, 340, 150, "Ticket rail")
    for i, t in enumerate(["#12\ndosa", "#13\ntea", "#14\nidli"]):
        d.box(f"t{i}", 310 + i * 105, 160, 90, 70, t, **CHIP)
    anchor(d, "rl", 290, 188)
    anchor(d, "rr", 630, 188)
    for i in range(3):
        d.node(f"c{i}", "worker", 850, 85 + i * 95, f"Cook {i + 1}", size=44)
        d.edge("rr", f"c{i}", color=GOOD)
    d.edge("w", "rl", "pins a ticket", color=BLUE)
    d.box("cust", 30, 290, 250, 64, "The customer hears\n\"order placed!\" straight away", **OKBOX)
    for i, (a, b) in enumerate([("Waiter", "producer"), ("Ticket", "message"), ("Ticket rail", "queue (in a broker)"), ("Cook", "consumer / worker")]):
        d.box(f"m{i}", 30 + i * 242, 385, 215, 64, f"{a}\n= {b}", **STEP)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("queue-vs-topic", "Queue vs topic: one worker per message, or a copy for everyone", 1000, 480,
                "A queue shares out work. A topic announces news. The difference is who receives each message.")
    d.group("a", "panel", 30, 75, 455, 310, "Queue: each message goes to ONE worker")
    d.node("aq", "queue", 70, 200, "resize-images")
    for i in range(3):
        d.node(f"aw{i}", "worker", 380, 100 + i * 100, f"Worker {i + 1}", size=44)
        d.edge("aq", f"aw{i}", f"msg {i + 1}", color=BLUE)
    d.group("b", "panel", 515, 75, 455, 310, "Topic: EVERY subscriber gets each message")
    d.node("bt", "topic", 555, 200, "OrderPlaced")
    for i, (icon, name) in enumerate([("email", "Email service"), ("inventory", "Inventory"), ("analytics", "Analytics")]):
        d.node(f"bs{i}", icon, 865, 100 + i * 100, name, size=44)
        d.edge("bt", f"bs{i}", "copy of order 901", color=GOOD)
    d.box("av", 30, 405, 455, 60, "Use it to share out work\nthumbnails to make, emails to send, videos to encode", **BLUEBOX)
    d.box("bv", 515, 405, 455, 60, "Use it to announce that something happened\nany number of services can react, independently", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("duplicate-delivery", "How the same message gets processed twice", 1000, 480,
                "The broker can't tell \"the consumer crashed after doing the work\" from \"it crashed before\". So it delivers again.")
    lifeline(d, "br", "Broker", 140, 85, 400)
    lifeline(d, "co", "Consumer", 520, 85, 400)
    msg(d, "m1", 140, 520, 160, "① msg 77: charge Ben ₹500", BLUE)
    d.box("done", 440, 190, 160, 32, "② charged ✓", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=12)
    d.box("crash", 440, 235, 160, 32, "③ crash before ack ✕", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    msg(d, "m2", 140, 520, 300, "④ no ack in 30 s → msg 77 again", HOT)
    d.box("twice", 430, 330, 180, 32, "⑤ charged twice?!", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=12)
    d.box("fix", 660, 140, 310, 230, "The fix: idempotent consumers\nGive every message a unique ID.\nIn the same transaction as the\nwork, record \"msg 77 done\".\n\nOn a repeat, the consumer sees\nmsg 77 is already done and just\nacks it, without charging again.", **OKBOX)
    d.box("n", 30, 420, 940, 40, "This is why most brokers promise at-least-once delivery: never lost, but sometimes repeated.", **BLUEBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("bathtub-backlog", "A queue is a bathtub: watch the inflow and the drain", 1000, 470,
                "If messages arrive faster than consumers finish them, the backlog grows every second until something gives.")
    d.box("tap", 90, 85, 260, 56, "Producers (the tap)\n1,000 messages per second in", **BLUEBOX)
    d.box("tub", 70, 175, 300, 150, "Backlog (the water level)\n+400 messages every second\nafter 1 minute: 24,000 waiting\nafter 1 hour: 1.4 million", **BADBOX)
    d.box("drain", 90, 360, 260, 56, "Consumers (the drain)\n600 messages per second out", **OKBOX)
    d.edge("tap", "tub", color=BLUE, width=2)
    d.edge("tub", "drain", color=GOOD, width=2)
    d.note(470, 105, "Three ways out:", size=13, color="#0F172A", weight="bold")
    d.box("f1", 470, 125, 500, 80, "Open the drain wider\nAdd consumers. Autoscale on queue depth or on the\nage of the oldest message.", **OKBOX)
    d.box("f2", 470, 220, 500, 80, "Turn the tap down (backpressure)\nSlow producers: rate-limit them, or reject new work with\n\"try later\" when the backlog is too big.", **WARN)
    d.box("f3", 470, 315, 500, 80, "Let the tub fill, for a while\nFine for a short spike if messages can wait. Make sure\nthe tub is big enough and the spike really ends.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("inline-vs-background", "Doing everything in the request vs doing it in the background", 1000, 490,
                "Same work, same total effort. The difference is how long Ben stares at a spinner.")
    x0, sc = 150, 0.27

    def bar(k, y, t1, t2, text, style):
        d.box(k, x0 + t1 * sc, y, max(2, (t2 - t1) * sc), 36, text, **style)
    save = dict(fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True, size=11)
    slow = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, size=11)
    job = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=11)
    d.note(30, 118, "Inline", size=12, color="#0F172A", weight="bold")
    bar("i1", 95, 0, 150, "save", save)
    bar("i2", 95, 150, 1050, "send email", slow)
    bar("i3", 95, 1050, 2550, "make invoice PDF", slow)
    bar("i4", 95, 2550, 2950, "warehouse", slow)
    d.note(x0 + 2950 * sc, 155, "Ben waits 2.95 s", size=12, color=BAD, weight="bold", anchor="end")
    d.note(30, 228, "Background", size=12, color="#0F172A", weight="bold")
    bar("b1", 205, 0, 150, "save", save)
    bar("b2", 205, 150, 180, "", dict(fill="#FCD34D", stroke="#F59E0B"))
    d.note(x0 + 190 * sc + 6, 228, "← enqueue 3 jobs, reply to Ben at 0.18 s", size=12, color=GOOD, weight="bold")
    for i, (t, name) in enumerate([(900, "worker: send email"), (1500, "worker: make invoice PDF"), (700, "worker: notify warehouse")]):
        bar(f"w{i}", 265 + i * 46, 180, 180 + t, name, job)
    for t in range(0, 3001, 500):
        d.note(x0 + t * sc, 420, f"{t / 1000:.1f} s", size=11, anchor="middle")
    d.box("line", x0, 400, 3000 * sc, 1, "", fill="#CBD5E1", stroke="#CBD5E1")
    d.box("n", 30, 440, 940, 34, "Rule of thumb: if the user doesn't need the result to see the next screen, do it in a background job.", **BLUEBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("log-vs-queue", "Queue vs log: a to-do list vs a ledger", 1000, 450,
                "A queue deletes a message once it's handled. Kafka's log keeps every message; each reader just remembers where it is.")
    d.group("a", "panel", 30, 75, 370, 250, "Queue: like a to-do list")
    d.box("done", 50, 110, 330, 40, "tasks 1–3 done → deleted", fill="#F1F5F9", stroke="#CBD5E1", color="#94A3B8", size=12, dashed=True)
    for i in range(3):
        d.box(f"q{i}", 50, 165 + i * 48, 330, 38, f"task {i + 4}", **STEP)
    d.group("b", "panel", 430, 75, 540, 250, "Log (Kafka): like a ledger with bookmarks")
    for i in range(8):
        d.box(f"l{i}", 450 + i * 62, 120, 56, 46, str(i), fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, size=13)
    d.note(940, 112, "new →", size=11, color=GREY, anchor="end")
    d.box("ra", 515, 225, 130, 50, "Analytics\nis at offset 3", fill="#FFFFFF", stroke="#7C3AED", color="#5B21B6", header=True, size=11)
    d.box("rs", 765, 225, 130, 50, "Search\nis at offset 6", fill="#FFFFFF", stroke="#16A34A", color="#166534", header=True, size=11)
    d.edge("ra", "l3", color=PURPLE)
    d.edge("rs", "l6", color=GOOD)
    d.box("av", 30, 345, 370, 80, "Gone once processed\nOne group of workers shares the\ntasks. Can't go back.", **WARN)
    d.box("bv", 430, 345, 540, 80, "Kept for days (or forever)\nMany readers, each at its own pace. A new reader, or a\nbuggy one that was fixed, can re-read from the start.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("broker-families", "Three kinds of message broker, in everyday terms", 1000, 470,
                "Most brokers are one of these three. Knowing which kind you need narrows the choice to a couple of products.")
    items = [("a", "sqs", "Simple managed queue", "A post box", "Drop messages in; workers\ncollect them. Nothing to\nrun or tune.\n\ne.g. Amazon SQS,\nGoogle Cloud Tasks", BLUEBOX),
             ("b", "router-svc", "Smart router", "A sorting office", "Reads each message's label\nand routes it by rules to the\nright queues, then hands\nmessages out.\n\ne.g. RabbitMQ, ActiveMQ", WARN),
             ("c", "stream", "Durable log", "A newspaper archive", "Keeps every edition in order.\nAny number of readers, each\nat their own page; old issues\ncan be re-read.\n\ne.g. Apache Kafka, Kinesis", OKBOX)]
    for i, (k, icon, title, head, body, style) in enumerate(items):
        x = 30 + i * 320
        d.node(k, icon, x + 122, 90, title)
        d.box(k + "b", x, 185, 300, 255, head + "\n" + body, **style)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("command-vs-event", "Command vs event: \"please do this\" vs \"this happened\"", 1000, 490,
                "A command asks one specific service to act. An event announces a fact; the sender doesn't know or care who listens.")
    d.group("a", "panel", 30, 75, 455, 300, "Command: ChargeCard")
    d.node("ac", "orders", 60, 180, "Checkout service")
    d.node("ap", "payment", 380, 180, "Payment service")
    d.edge("ac", "ap", "ChargeCard(order 901, ₹1200)", color=BLUE)
    d.box("an", 50, 300, 415, 60, "One named receiver. Imperative (\"do X\").\nThe receiver may refuse: \"card declined\".", **BLUEBOX)
    d.group("b", "panel", 515, 75, 455, 300, "Event: OrderPlaced")
    d.node("bo", "orders", 540, 180, "Order service")
    d.node("bt", "topic", 680, 180, "topic")
    for i, (icon, name) in enumerate([("email", "Email"), ("inventory", "Inventory"), ("analytics", "Analytics")]):
        d.node(f"bs{i}", icon, 880, 92 + i * 66, name, size=36)
        d.edge("bt", f"bs{i}", color=GOOD)
    d.edge("bo", "bt", "OrderPlaced", color=GOOD)
    d.box("bn", 535, 300, 415, 60, "Any number of listeners, added without changing\nthe sender. Past tense: it already happened.", **OKBOX)
    d.box("n", 30, 395, 940, 70, "How to tell them apart\nCommands are verbs in the imperative (PlaceOrder, SendEmail, ChargeCard). Events are past-tense facts\n(OrderPlaced, EmailSent, PaymentFailed). Event-driven systems are built mostly from events.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("dual-write-failure", "The dual-write problem: two systems, no shared transaction", 1000, 520,
                "Saving to the database and publishing to the broker are two separate actions. A crash between them leaves the two disagreeing.")
    for k, x0, title, steps, result in [
        ("a", 30, "Save first, then publish", [("① INSERT order 901", OKBOX), ("② server crashes", BADBOX), ("③ OrderPlaced is never published", BADBOX)],
         "Order exists, but no confirmation email\nand no stock update. Ben is confused."),
        ("b", 515, "Publish first, then save", [("① publish OrderPlaced for 901", OKBOX), ("② INSERT fails (database error)", BADBOX), ("③ warehouse packs order 901 anyway", BADBOX)],
         "The warehouse ships an order that\ndoesn't exist in the database.")]:
        d.group(k, "secure", x0, 75, 455, 320, title)
        for i, (text, st) in enumerate(steps):
            d.box(f"{k}{i}", x0 + 20, 115 + i * 62, 415, 46, text, **st)
            if i:
                d.edge(f"{k}{i - 1}", f"{k}{i}", color=GREY)
        d.box(f"{k}r", x0 + 20, 310, 415, 65, result, fill="#FFFFFF", stroke="#FCA5A5", color="#991B1B", align="left", size=12)
    d.box("fix", 30, 415, 940, 80, "The fix: the transactional outbox\nIn ONE database transaction, insert the order AND a row in an outbox table describing the event.\nA separate relay reads the outbox and publishes. If anything crashes, the relay simply retries later.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("no-global-transaction", "Why microservices can't just use one big transaction", 1000, 500,
                "Each service owns its own database. No single BEGIN … COMMIT can cover all three, so a failure halfway leaves things inconsistent.")
    d.group("g", "secure", 30, 75, 940, 210, "BEGIN … COMMIT across three databases? Not available")
    for i, (icon, name) in enumerate([("orders", "Order service"), ("payment", "Payment service"), ("inventory", "Inventory service")]):
        x = 140 + i * 330
        d.node(f"s{i}", icon, x, 110, name, size=48)
        d.node(f"d{i}", "db", x + 110, 110, "its own DB", size=48)
        d.edge(f"s{i}", f"d{i}", color=GREY)
    d.box("why", 60, 215, 880, 50, "Each database can only roll back its own changes. If stock reservation fails, the card is already charged.", fill="#FFFFFF", stroke="#FCA5A5", color="#991B1B", size=12)
    d.note(30, 320, "A saga: local steps, each with an undo (a compensation)", size=13, color="#0F172A", weight="bold")
    fw = [("Create order", OKBOX), ("Charge card", OKBOX), ("Reserve stock ✕", BADBOX)]
    for i, (t, st) in enumerate(fw):
        d.box(f"f{i}", 30 + i * 330, 335, 280, 44, t, **st)
        if i:
            d.edge(f"f{i - 1}", f"f{i}", color=GOOD)
    bw = [("Cancel order", WARN), ("Refund card", WARN)]
    for i, (t, st) in enumerate(bw):
        d.box(f"r{i}", 30 + i * 330, 420, 280, 44, t, **st)
    d.edge("f2", "r1", "then undo", color=HOT, points=[(800, 442)])
    d.edge("r1", "r0", color=HOT)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("results-timing", "Batch vs stream: when do the results arrive?", 1000, 470,
                "The same events, processed two ways. Batch waits and does them all at once; stream handles each one as it arrives.")
    x0, ph = 235, 26.0  # px per hour, 0..28 h

    def X(h):
        return x0 + h * ph
    rows = [("Events (orders)", 100), ("Stream: each within seconds", 175), ("Batch: nightly job", 250)]
    for label, y in rows:
        d.note(30, y + 20, label, size=12, color="#0F172A", weight="bold")
    events = [1, 3, 6, 9, 10, 13, 15, 17, 19, 22]
    for i, h in enumerate(events):
        d.box(f"e{i}", X(h) - 7, 100, 14, 28, "", fill="#93C5FD", stroke="#2563EB")
        d.box(f"s{i}", X(h) - 5, 175, 14, 28, "", fill="#86EFAC", stroke="#16A34A")
    d.box("batch", X(26), 250, ph * 1.5, 28, "", fill="#FCD34D", stroke="#F59E0B")
    d.note(X(26) - 8, 269, "all of yesterday at 02:00 →", size=11, color="#78350F", anchor="end")
    d.box("axis", x0, 315, 28 * ph, 1, "", fill="#CBD5E1", stroke="#CBD5E1")
    for h, lab in [(0, "00:00"), (6, "06:00"), (12, "12:00"), (18, "18:00"), (24, "00:00"), (28, "04:00")]:
        d.note(X(h), 335, lab, size=11, anchor="middle")
    d.note(X(12), 355, "day 1", size=11, color=GREY, anchor="middle")
    d.note(X(26), 355, "day 2", size=11, color=GREY, anchor="middle")
    d.box("bv", 30, 380, 455, 70, "Batch\nEfficient for big jobs; answers hours late.\nReports, billing, search indexes, ML training.", **WARN)
    d.box("sv", 515, 380, 455, 70, "Stream\nAnswers in seconds; harder to build and run.\nFraud checks, live dashboards, alerts.", **OKBOX)
    d.write(OUT)
