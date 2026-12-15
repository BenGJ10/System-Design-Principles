"""Diagrams for Messaging and Processing/ (chapter 6)."""
from gen import Diagram

CHAPTER_DIR = "Messaging and Processing"
HOT = "#EA580C"
GOOD = "#16A34A"
BAD = "#DC2626"
BLUE = "#0891B2"
PURPLE = "#7C3AED"
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=11)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=11)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=11)
INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=11)
MSG = dict(fill="#FDF2F8", stroke="#F9A8D4", color="#9D174D", header=True, size=11)


def queue_box(d, qid, x, y, w, label, msgs, h=64):
    """Draw a queue as a group with message boxes inside (newest on the left)."""
    d.group(qid, "panel", x, y, w, h + 36, label)
    mw = 46
    gap = (w - 20 - len(msgs) * mw) / max(len(msgs) - 1, 1)
    for i, m in enumerate(msgs):
        d.box(f"{qid}_m{i}", x + 10 + i * (mw + gap), y + 30, mw, h - 20, m, **MSG)


def _build(OUT):
    # 1. Sync vs async ------------------------------------------------------------------
    d = Diagram("sync-vs-async", "Synchronous call chain vs asynchronous with a queue", 1000, 520,
                "Placing an order. Sync: the user waits for every step. Async: the user waits only for what's essential.")
    d.group("s", "secure", 30, 75, 455, 405, "Synchronous: total = sum of every step")
    d.node("u1", "mobile", 60, 120, "User")
    d.node("api1", "app", 215, 120, "Order API")
    d.node("pay1", "payment", 380, 120, "Payment\n300 ms")
    d.node("mail1", "email", 215, 265, "Email service\n800 ms (slow)")
    d.node("inv1", "inventory", 380, 265, "Inventory\n200 ms")
    d.edge("u1", "api1", "waits…")
    d.edge("api1", "pay1")
    d.edge("api1", "mail1")
    d.edge("api1", "inv1")
    d.box("sn", 50, 380, 415, 80, "User waits ≈ 1.3 s. If email is down,\nthe whole order fails.", **BADBOX)
    d.group("a", "panel", 515, 75, 455, 405, "Asynchronous: respond fast, finish later")
    d.node("u2", "mobile", 545, 120, "User")
    d.node("api2", "app", 690, 120, "Order API")
    d.node("pay2", "payment", 870, 120, "Payment\n(still sync)")
    d.node("q", "queue", 690, 265, "Queue\n\"order placed\"")
    d.node("w1", "email", 870, 230, "Email worker", size=44)
    d.node("w2", "inventory", 870, 320, "Inventory worker", size=44)
    d.edge("u2", "api2", "≈ 350 ms")
    d.edge("api2", "pay2")
    d.edge("api2", "q", "enqueue")
    d.edge("q", "w1", dashed=True)
    d.edge("q", "w2", dashed=True)
    d.box("an", 535, 400, 415, 60, "Email down? Messages wait in the queue;\nthe order still succeeds.", **OKBOX)
    d.write(OUT)

    # 2. Queue anatomy ------------------------------------------------------------------------
    d = Diagram("queue-anatomy", "Anatomy of a message queue", 1000, 470,
                "Producers add messages; the broker stores them durably; competing consumers each take a different message.")
    d.node("p1", "app", 40, 110, "Producer\n(web app)")
    d.node("p2", "app", 40, 280, "Producer\n(mobile API)")
    queue_box(d, "q", 210, 170, 380, "Queue: \"resize-images\"  (broker stores durably)", ["m7", "m6", "m5", "m4", "m3", "m2"])
    d.node("c1", "worker", 700, 80, "Consumer 1\nworking on m1")
    d.node("c2", "worker", 700, 210, "Consumer 2")
    d.node("c3", "worker", 700, 340, "Consumer 3")
    d.edge("p1", "q", "send")
    d.edge("p2", "q", "send")
    d.edge("q", "c1", "receive")
    d.edge("q", "c2")
    d.edge("q", "c3")
    d.box("ack", 820, 150, 160, 160, "Ack / delete\nAfter success the\nconsumer acks and\nthe message is gone.\nNo ack in time?\nIt becomes visible\nagain (redelivery).", **INFO)
    d.note(222, 300, "← newest", color="#64748B")
    d.note(578, 300, "oldest (delivered next) →", color="#64748B", anchor="end")
    d.write(OUT)

    # 3. Pub/sub fan-out ------------------------------------------------------------------------
    d = Diagram("pubsub-fanout", "Publish–subscribe: one event, many independent subscribers", 1000, 470,
                "The publisher doesn't know who listens. Each subscriber gets its own copy and reacts in its own way.")
    d.node("orders", "orders", 60, 190, "Order service\n(publisher)")
    d.node("topic", "topic", 330, 190, "Topic\n\"order.placed\"", size=64)
    d.node("s1", "email", 660, 60, "Email service\nsend receipt")
    d.node("s2", "inventory", 660, 175, "Inventory service\nreserve stock")
    d.node("s3", "analytics", 660, 290, "Analytics\nupdate dashboards")
    d.node("s4", "shipping", 860, 175, "Shipping (added\nlater, no code change\nin Order service)")
    d.edge("orders", "topic", "publish once")
    d.edge("topic", "s1", "copy")
    d.edge("topic", "s2", "copy")
    d.edge("topic", "s3", "copy")
    d.edge("topic", "s4", "new subscriber", dashed=True, color=GOOD, points=[(362, 430), (888, 430)])
    d.write(OUT)

    # 4. SNS + SQS fan-out -------------------------------------------------------------------------
    d = Diagram("sns-sqs-fanout", "Durable fan-out on AWS: SNS topic → one SQS queue per subscriber", 1000, 470,
                "Each subscriber gets its own queue, so it can be slow, down or retrying without affecting the others.")
    d.node("pub", "ec2", 60, 190, "Order service")
    d.node("sns", "sns", 280, 190, "SNS topic\norder-placed")
    for i, (name, worker) in enumerate((("email-queue", "Email worker"), ("inventory-queue", "Inventory worker"),
                                        ("analytics-queue", "Analytics worker"))):
        y = 70 + i * 125
        d.node(f"q{i}", "sqs", 520, y, f"SQS: {name}")
        d.node(f"w{i}", "lambda", 780, y, worker)
        d.edge("sns", f"q{i}")
        d.edge(f"q{i}", f"w{i}", "poll")
    d.edge("pub", "sns", "publish")
    d.write(OUT)

    # 5. Idempotent consumer ---------------------------------------------------------------------
    d = Diagram("idempotent-consumer", "Idempotent consumer: at-least-once delivery, effectively-once effect", 1000, 450,
                "Duplicates will arrive. Record each processed message ID in the same transaction as the work, and skip repeats.")
    queue_box(d, "q", 30, 160, 230, "Queue", ["e42", "e42", "e41"])
    d.node("c", "worker", 340, 180, "Consumer")
    d.node("db", "db", 640, 180, "Database")
    d.box("tx", 560, 300, 410, 120, "One transaction:\nINSERT INTO processed_messages(id) VALUES ('e42');\n   ↳ fails on duplicate key? skip, already done\nUPDATE accounts SET balance = balance + 100 …;\nCOMMIT;  then ack the message",
          fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=11, mono=False)
    d.edge("q", "c", "e42 (twice!)", color=HOT)
    d.edge("c", "db", "dedup + work\nin one transaction")
    d.box("r", 760, 80, 210, 110, "Result\nfirst e42 → applied\nsecond e42 → skipped\nbalance changes once", **OKBOX)
    d.write(OUT)

    # 6. Ordering with partitions ----------------------------------------------------------------
    d = Diagram("ordering-partitions", "Ordering: guaranteed per key, not globally", 1000, 500,
                "Messages with the same key go to the same partition, so one consumer sees them in order.")
    d.node("p", "orders", 40, 200, "Producer\nkey = order_id")
    d.group("t", "panel", 220, 70, 470, 390, "Topic \"order-events\" (3 partitions)")
    rows = [("P0", ["A:created", "A:paid", "A:shipped"]), ("P1", ["B:created", "B:paid", "D:created"]),
            ("P2", ["C:created", "C:cancelled", ""])]
    for i, (pname, msgs) in enumerate(rows):
        y = 105 + i * 120
        d.box(f"pl{i}", 235, y, 50, 90, pname, fill="#F5F3FF", stroke="#A78BFA", color="#5B21B6", header=True)
        for j, m in enumerate(msgs):
            if m:
                d.box(f"m{i}{j}", 300 + j * 125, y + 22, 115, 46, m, **MSG)
        d.node(f"c{i}", "worker", 800, y + 20, f"Consumer {i + 1}", size=52)
        d.edge(f"pl{i}", f"c{i}", points=[(260, y + 100), (826, y + 100)], color="#94A3B8")
    d.edge("p", "pl0", "hash(A) → P0", color=HOT)
    d.edge("p", "pl1")
    d.edge("p", "pl2")
    d.note(500, 490, "Order A's events are always created → paid → shipped. A vs B relative order is NOT guaranteed.",
           anchor="middle", color="#475569")
    d.write(OUT)

    # 7. Retries and DLQ --------------------------------------------------------------------------
    d = Diagram("retry-dlq", "Retries with backoff, then a dead-letter queue", 1000, 470,
                "Transient failures get retried. Messages that keep failing are parked in a DLQ so they don't block everything else.")
    d.node("q", "queue", 60, 190, "Main queue")
    d.node("c", "worker", 300, 190, "Consumer")
    d.node("ok", "db", 560, 190, "Done\n(acked)")
    d.node("retry", "clock", 560, 64, "Retry later\n1s, 2s, 4s, 8s … + jitter")
    d.node("dlq", "dlq", 560, 330, "Dead-letter queue\n(after 5 attempts)")
    d.node("alert", "alert", 830, 330, "Alert + inspect\nfix, then redrive")
    d.edge("q", "c", "receive")
    d.edge("c", "ok", "success", color=GOOD)
    d.edge("c", "retry", "transient error\n(timeout, 503)", color=HOT)
    d.edge("retry", "q", "back to queue", dashed=True, color=HOT, points=[(500, 92), (88, 92)])
    d.edge("c", "dlq", "poison message\n(max attempts)", color=BAD)
    d.edge("dlq", "alert")
    d.edge("alert", "q", "redrive", dashed=True, color=BLUE, points=[(858, 440), (88, 440)])
    d.write(OUT)

    # 8. Backpressure and autoscaling ------------------------------------------------------------------
    d = Diagram("backpressure", "Backlog, backpressure and scaling consumers", 1000, 470,
                "The queue absorbs a spike. Consumers scale on queue depth / lag; if the backlog keeps growing, slow the producers down.")
    d.node("prod", "users", 40, 190, "Spike: 5,000 msg/s")
    queue_box(d, "q", 210, 160, 330, "Queue depth: 120,000 and growing", ["m", "m", "m", "m", "m", "m"])
    d.group("pool", "net", 620, 70, 170, 360, "Consumers (auto-scaled)")
    for i in range(4):
        d.node(f"w{i}", "worker", 678, 95 + i * 82, f"Worker {i + 1}" if i < 3 else "+ new", size=40)
    d.node("db", "db", 880, 190, "Database\n(the real limit)")
    d.edge("prod", "q")
    for i in range(4):
        d.edge("q", f"w{i}", dashed=i == 3)
        d.edge(f"w{i}", "db", color="#94A3B8")
    d.box("rules", 210, 310, 330, 140, "Scaling rule (example)\nbacklog per worker > 1,000 → add workers\nworkers capped at what the DB can take\nstill growing? apply backpressure:\nrate-limit producers / return 429 / shed load",
          **WARN)
    d.write(OUT)

    # 9. Background jobs ------------------------------------------------------------------------
    d = Diagram("task-queue", "Background jobs with a task queue", 1000, 470,
                "The web request enqueues a job and returns. Workers run it; a scheduler adds recurring and delayed jobs.")
    d.node("web", "app", 80, 110, "Web app\nenqueue send_welcome")
    d.node("cron", "calendar", 80, 300, "Scheduler\n(every day 02:00)")
    d.node("broker", "broker", 380, 200, "Broker\n(Redis / RabbitMQ / SQS)")
    d.group("ws", "net", 620, 70, 200, 330, "Workers")
    d.node("w1", "worker", 692, 100, "Worker 1")
    d.node("w2", "worker", 692, 270, "Worker 2")
    d.node("res", "db", 890, 190, "Result store /\njob status")
    d.edge("web", "broker", "job")
    d.edge("cron", "broker", "scheduled job")
    d.edge("broker", "w1")
    d.edge("broker", "w2")
    d.edge("w1", "res", dashed=True)
    d.edge("w2", "res", dashed=True)
    d.note(450, 440, "Examples: Celery (Python), Sidekiq (Ruby), BullMQ (Node.js), Hangfire (.NET), Spring + RabbitMQ (Java)",
           anchor="middle", color="#64748B")
    d.write(OUT)

    # 10. Kafka anatomy ----------------------------------------------------------------------------
    d = Diagram("kafka-anatomy", "Kafka: topics, partitions, offsets and consumer groups", 1000, 600,
                "A topic is split into partitions: append-only logs. Each consumer group reads every message, tracking its own offsets.")
    d.node("p", "app", 40, 230, "Producers")
    d.group("t", "panel", 190, 70, 480, 440, "Topic \"clicks\": 3 partitions spread over brokers")
    for i in range(3):
        y = 110 + i * 135
        d.box(f"lab{i}", 205, y, 70, 80, f"Partition {i}\n(broker {i + 1})", fill="#F5F3FF", stroke="#A78BFA", color="#5B21B6",
              header=True, size=10)
        for j in range(6):
            d.box(f"o{i}{j}", 285 + j * 60, y + 18, 52, 44, str(j), fill="#FFFFFF" if j < 4 else "#FDF2F8",
                  stroke="#94A3B8" if j < 4 else "#F9A8D4", header=True, size=12)
        d.note(285 + 3 * 60 + 26, y + 80, "↑ group A at offset 4", anchor="middle", color=BLUE, size=10)
        d.edge("p", f"lab{i}", color="#94A3B8")
    d.note(430, 495, "offsets: 0 1 2 3 … new messages are appended on the right →", anchor="middle", color="#64748B")
    d.group("ga", "net", 700, 70, 270, 270, "Consumer group A (billing)")
    for i in range(3):
        d.node(f"a{i}", "worker", 720 + i * 82, 130, f"A{i + 1}\nP{i}", size=44)
    d.group("gb", "edge", 700, 360, 270, 150, "Consumer group B (analytics)")
    d.node("b0", "worker", 810, 395, "B1: all 3 partitions", size=44)
    d.box("rule", 720, 230, 230, 90, "In a group, each partition\nis read by ONE consumer.\nMax useful consumers\n= number of partitions.", **INFO)
    d.note(500, 560, "Messages are not deleted on read: they're kept for the retention period (e.g. 7 days), so groups can replay.",
           anchor="middle", color="#475569")
    d.write(OUT)

    # 11. Kafka replication --------------------------------------------------------------------------
    d = Diagram("kafka-replication", "Kafka replication: leader, followers and in-sync replicas", 1000, 430,
                "Each partition has one leader and followers on other brokers. With acks=all, a write is committed once all in-sync replicas have it.")
    d.node("prod", "app", 50, 170, "Producer\nacks=all")
    for i, (role, col) in enumerate((("Leader", "#DB2777"), ("Follower (ISR)", "#7C3AED"), ("Follower (ISR)", "#7C3AED"))):
        x = 300 + i * 230
        d.group(f"b{i}", "panel", x, 80, 200, 220, f"Broker {i + 1}")
        d.box(f"r{i}", x + 20, 140, 160, 60, f"clicks-P0\n{role}", fill="#FDF2F8" if i == 0 else "#F5F3FF",
              stroke=col, color="#1E293B", header=True)
    d.edge("prod", "r0", "write")
    d.edge("r0", "r1", "replicate", color=PURPLE)
    d.edge("r0", "r2", "replicate", color=PURPLE, points=[(400, 250), (790, 250)])
    d.box("n", 300, 320, 660, 80, "Broker 1 dies → a follower from the ISR becomes leader, with no committed data lost.\nreplication.factor=3 + min.insync.replicas=2 + acks=all is a common durable setup.", **OKBOX)
    d.write(OUT)

    # 12. Choreography vs orchestration -----------------------------------------------------------------
    d = Diagram("choreography-vs-orchestration", "Choreography vs orchestration", 1000, 500,
                "Who drives a multi-step workflow? Services reacting to each other's events, or one coordinator giving commands.")
    d.group("ch", "panel", 30, 75, 455, 395, "Choreography: services react to events")
    d.node("o", "orders", 60, 110, "Order svc")
    d.node("bus", "topic", 220, 230, "Event bus")
    d.node("p", "payment", 380, 110, "Payment svc")
    d.node("i", "inventory", 60, 350, "Inventory svc")
    d.node("s", "shipping", 380, 350, "Shipping svc")
    d.edge("o", "bus", "OrderPlaced")
    d.edge("bus", "p", "→ charge")
    d.edge("p", "bus", "PaymentDone", points=[(408, 258)])
    d.edge("bus", "i", "→ reserve")
    d.edge("bus", "s", "→ ship")
    d.group("or", "panel", 515, 75, 455, 395, "Orchestration: a coordinator commands")
    d.node("orc", "stepfunctions", 715, 215, "Order saga\norchestrator", size=64)
    d.node("o2", "orders", 545, 110, "Order svc")
    d.node("p2", "payment", 880, 110, "Payment svc")
    d.node("i2", "inventory", 545, 350, "Inventory svc")
    d.node("s2", "shipping", 880, 350, "Shipping svc")
    d.edge("orc", "p2", "1. charge", both=True)
    d.edge("orc", "i2", "2. reserve", both=True)
    d.edge("orc", "s2", "3. ship", both=True)
    d.edge("o2", "orc", "start")
    d.write(OUT)

    # 13. Event sourcing + CQRS ----------------------------------------------------------------------
    d = Diagram("event-sourcing", "Event sourcing with CQRS read models", 1000, 470,
                "Store the facts (events), not just the latest state. Rebuild state by replaying; build query-friendly views from the same stream.")
    d.node("cmd", "app", 40, 190, "Commands\n(deposit, withdraw)")
    d.group("es", "panel", 210, 80, 400, 320, "Event store: append-only log for account 42")
    for i, e in enumerate(["1 AccountOpened", "2 Deposited ₹1,000", "3 Withdrew ₹300", "4 Deposited ₹500"]):
        d.box(f"e{i}", 230, 120 + i * 65, 360, 48, e, fill="#FFFFFF", stroke="#94A3B8", header=True, align="left", size=12)
    d.node("v1", "db", 700, 90, "Read model: balance\n= ₹1,200")
    d.node("v2", "analytics", 700, 300, "Read model: monthly\nstatement / analytics")
    d.edge("cmd", "es", "append event")
    d.edge("es", "v1", "project", color=BLUE)
    d.edge("es", "v2", "project", color=BLUE)
    d.box("q", 830, 180, 150, 100, "Queries read\nthe projections,\nnever the log\n(CQRS)", **INFO)
    d.write(OUT)

    # 14. Transactional outbox ----------------------------------------------------------------------
    d = Diagram("transactional-outbox", "The transactional outbox: never lose (or invent) an event", 1000, 470,
                "Write the business change and the event in ONE database transaction. A relay publishes the event afterwards.")
    d.node("svc", "orders", 50, 190, "Order service")
    d.group("db", "panel", 240, 80, 330, 300, "Order database: one transaction")
    d.box("t1", 260, 120, 290, 80, "orders\nINSERT order 901 (status=PLACED)", fill="#FFFFFF", stroke="#94A3B8", header=True, size=11)
    d.box("t2", 260, 240, 290, 80, "outbox\nINSERT {type: OrderPlaced, id: 901}", fill="#FDF2F8", stroke="#F9A8D4", color="#9D174D", header=True, size=11)
    d.node("relay", "processor", 640, 250, "Relay: poller\nor CDC (Debezium)")
    d.node("broker", "broker", 860, 250, "Broker\n(Kafka / SQS)")
    d.edge("svc", "db", "BEGIN … COMMIT")
    d.edge("t2", "relay", "read new rows /\nlog changes")
    d.edge("relay", "broker", "publish,\nthen mark sent")
    d.box("why", 640, 80, 330, 110, "Why not \"save, then publish\"?\nCrash between the two → order saved,\nevent lost (or event sent for an order\nthat rolled back).", **BADBOX)
    d.write(OUT)

    # 15. Saga with compensation ---------------------------------------------------------------------
    d = Diagram("saga-compensation", "A saga: local steps forward, compensations backward", 1000, 430,
                "There's no transaction across services, so each step has an \"undo\". If step 3 fails, steps 2 and 1 are undone in reverse.")
    steps = [("s1", "orders", "1. Create order\n(PENDING)"), ("s2", "payment", "2. Charge card"),
             ("s3", "inventory", "3. Reserve stock\n✕ out of stock")]
    for i, (sid, icon, lab) in enumerate(steps):
        d.node(sid, icon, 120 + i * 300, 110, lab)
    d.edge("s1", "s2", "ok", color=GOOD)
    d.edge("s2", "s3", "ok", color=GOOD)
    comps = [("c1", "1′. Cancel order\n(CANCELLED)"), ("c2", "2′. Refund card")]
    for i, (cid, lab) in enumerate(comps):
        d.node(cid, "undo", 120 + i * 300, 290, lab)
    d.edge("s3", "c2", "fails → compensate", color=BAD, dashed=True)
    d.edge("c2", "c1", "then", color=BAD, dashed=True)
    d.box("n", 690, 270, 290, 110, "Compensations must be\nidempotent and retryable:\nthey run after failures and\nmay be delivered twice.", **WARN)
    d.write(OUT)

    # 16. Batch vs stream -----------------------------------------------------------------------------
    d = Diagram("batch-vs-stream", "Batch processing vs stream processing", 1000, 500,
                "Batch processes a big bounded pile of data on a schedule. Streaming processes an endless flow of events as they arrive.")
    d.group("b", "panel", 30, 75, 455, 380, "Batch: high throughput, results later")
    d.node("src1", "bucket", 60, 130, "Data lake (S3)\nyesterday's events")
    d.node("job", "processor", 240, 130, "Nightly Spark job\n02:00")
    d.node("wh", "analytics", 400, 130, "Warehouse\nreport ready 03:00")
    d.edge("src1", "job")
    d.edge("job", "wh")
    d.box("bn", 50, 270, 415, 160, "Bounded input; reprocess easily\nTypical latency: minutes to hours\nUse: daily reports, billing runs, ML training,\nbackfills, search index rebuilds\nTools: Spark, Hadoop MapReduce, dbt, BigQuery", **INFO)
    d.group("s", "panel", 515, 75, 455, 380, "Streaming: continuous, results in seconds")
    d.node("ev", "users", 545, 130, "Live events")
    d.node("k", "stream", 680, 130, "Kafka topic")
    d.node("fl", "processor", 810, 130, "Flink / Kafka\nStreams (windows)")
    d.node("dash", "alert", 900, 260, "Fraud alert /\nlive dashboard", size=48)
    d.edge("ev", "k")
    d.edge("k", "fl")
    d.edge("fl", "dash")
    d.box("sn", 535, 330, 330, 100, "Unbounded input; windows, state\nTypical latency: ms to seconds\nUse: fraud, monitoring, live counts", **INFO)
    d.write(OUT)

    # 17. Event-driven overview -----------------------------------------------------------------------
    d = Diagram("event-driven-overview", "An event-driven e-commerce backend", 1000, 520,
                "Services publish facts about what happened. Others subscribe and react, and nobody calls anybody directly for side effects.")
    d.node("api", "gateway", 40, 210, "API gateway")
    d.node("ord", "orders", 220, 100, "Order service")
    d.node("usr", "user", 220, 330, "User service")
    d.node("bus", "broker", 470, 210, "Event broker\n(Kafka / EventBridge)", size=64)
    d.node("pay", "payment", 760, 50, "Payment")
    d.node("inv", "inventory", 760, 150, "Inventory")
    d.node("mail", "email", 760, 250, "Notifications")
    d.node("srch", "analytics", 760, 350, "Search index")
    d.node("bi", "bucket", 760, 440, "Data lake", size=44)
    d.edge("api", "ord")
    d.edge("api", "usr")
    d.edge("ord", "bus", "OrderPlaced")
    d.edge("usr", "bus", "UserRegistered")
    for t in ("pay", "inv", "mail", "srch", "bi"):
        d.edge("bus", t)
    d.write(OUT)


def build(OUT):
    _build(OUT)
    import messaging_basics
    messaging_basics.build(OUT)
