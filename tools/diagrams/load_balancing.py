"""Diagrams for Load Balancing/ (chapter 3)."""
from gen import Diagram

CHAPTER_DIR = "Load Balancing"
HOT = "#EA580C"     # highlighted edge
GOOD = "#16A34A"
BAD = "#DC2626"


def _build(OUT):
    # 1. What a load balancer does ------------------------------------------------
    d = Diagram("lb-overview", "What a load balancer does", 960, 520,
                "One public address in front of many servers. Traffic goes only to servers that pass health checks.")
    d.node("users", "users", 50, 200, "Users")
    d.node("lb", "lb", 250, 200, "Load balancer\napi.example.com")
    d.group("pool", "net", 430, 75, 500, 410, "Server pool (target group)")
    d.node("s1", "server", 500, 110, "Server 1")
    d.node("s2", "server", 500, 225, "Server 2")
    d.node("s3", "server", 500, 340, "Server 3")
    d.node("s4", "server-down", 780, 225, "Server 4\nunhealthy")
    d.edge("users", "lb", "HTTPS")
    d.edge("lb", "s1", "33%")
    d.edge("lb", "s2", "33%")
    d.edge("lb", "s3", "33%")
    d.edge("lb", "s4", "health check: GET /health → timeout, so no traffic is sent", dashed=True, color=BAD,
           points=[(278, 455), (808, 455)])
    d.write(OUT)

    # 2. L4 vs L7 -------------------------------------------------------------------
    d = Diagram("l4-vs-l7", "Layer 4 vs Layer 7 load balancing", 1000, 500,
                "L4 sees only addresses and ports. L7 reads the HTTP request, so it can route by path, host or header.")
    d.group("l4", "panel", 30, 75, 450, 395, "Layer 4 (transport)")
    d.node("c1", "laptop", 60, 230, "Client")
    d.node("lb4", "lb", 200, 230, "L4 LB\nsees: IP + port")
    d.node("a1", "server", 380, 120, "Server A")
    d.node("a2", "server", 380, 230, "Server B")
    d.node("a3", "server", 380, 340, "Server C")
    d.edge("c1", "lb4", "TCP :443")
    d.edge("lb4", "a1")
    d.edge("lb4", "a2")
    d.edge("lb4", "a3")
    d.note(255, 450, "Forwards whole connections. Fast, protocol-agnostic.", anchor="middle", color="#475569")
    d.group("l7", "panel", 520, 75, 450, 395, "Layer 7 (application)")
    d.node("c2", "laptop", 550, 230, "Client")
    d.node("lb7", "lb", 690, 230, "L7 LB\nreads URL + headers")
    d.node("api", "app", 880, 110, "API servers")
    d.node("img", "server", 880, 230, "Image servers")
    d.node("adm", "server", 880, 350, "Admin app")
    d.edge("c2", "lb7", "HTTPS")
    d.edge("lb7", "api", "/api/*")
    d.edge("lb7", "img", "/images/*")
    d.edge("lb7", "adm", "host: admin.*")
    d.note(745, 450, "Terminates TLS, reads each request, routes by content.", anchor="middle", color="#475569")
    d.write(OUT)

    # 3. Where load balancers sit ------------------------------------------------------
    d = Diagram("lb-tiers", "External and internal load balancers", 1000, 400,
                "A public LB fronts the web tier; internal LBs spread calls between private service tiers.")
    d.node("u", "users", 40, 170, "Users")
    d.node("elb", "lb", 190, 170, "External LB\n(public subnet)")
    d.group("web", "net", 300, 80, 200, 280, "Web / API tier")
    d.node("w1", "app", 372, 110, "Web 1")
    d.node("w2", "app", 372, 250, "Web 2")
    d.node("ilb", "lb", 560, 170, "Internal LB\n(private subnet)")
    d.group("svc", "net", 670, 80, 170, 280, "Order service")
    d.node("o1", "server", 727, 110, "Order 1")
    d.node("o2", "server", 727, 250, "Order 2")
    d.node("db", "db", 890, 170, "Database")
    d.edge("u", "elb")
    d.edge("elb", "w1")
    d.edge("elb", "w2")
    d.edge("w1", "ilb")
    d.edge("w2", "ilb")
    d.edge("ilb", "o1")
    d.edge("ilb", "o2")
    d.edge("svc", "db")
    d.write(OUT)

    # 4. Round robin vs weighted round robin ------------------------------------------
    d = Diagram("algo-round-robin", "Round robin vs weighted round robin", 1000, 450,
                "Both take turns in a fixed order. Weighted round robin gives bigger servers more turns.")
    d.group("rr", "panel", 30, 75, 450, 340, "Round robin: equal turns")
    d.box("q1", 50, 205, 90, 60, "requests\n1 2 3 4 5 6", header=True)
    d.node("lb1", "lb", 190, 205, "LB")
    d.node("r1", "server", 380, 100, "S1 gets 1, 4")
    d.node("r2", "server", 380, 210, "S2 gets 2, 5")
    d.node("r3", "server", 380, 320, "S3 gets 3, 6")
    d.edge("q1", "lb1")
    d.edge("lb1", "r1")
    d.edge("lb1", "r2")
    d.edge("lb1", "r3")
    d.group("wrr", "panel", 520, 75, 450, 340, "Weighted: weights 3 : 1 : 1")
    d.box("q2", 540, 205, 90, 60, "requests\n1 2 3 4 5", header=True)
    d.node("lb2", "lb", 680, 205, "LB")
    d.node("w1", "server", 860, 95, "Big (w=3)\ngets 1, 2, 3", size=72)
    d.node("w2", "server", 868, 225, "Small (w=1)\ngets 4")
    d.node("w3", "server", 868, 330, "Small (w=1)\ngets 5", size=48)
    d.edge("q2", "lb2")
    d.edge("lb2", "w1", "60%", color=HOT)
    d.edge("lb2", "w2", "20%")
    d.edge("lb2", "w3", "20%")
    d.write(OUT)

    # 5. Least connections ------------------------------------------------------------
    d = Diagram("algo-least-connections", "Least connections (and least response time)", 960, 430,
                "The LB tracks live load and sends each new request to the least busy server.")
    d.box("new", 40, 190, 110, 50, "new request", fill="#FFF7ED", stroke=HOT, color="#9A3412", header=True)
    d.node("lb", "lb", 230, 185, "LB tracks\nactive connections")
    d.node("s1", "server", 520, 90, "Server 1")
    d.node("s2", "server", 520, 205, "Server 2")
    d.node("s3", "server", 520, 320, "Server 3")
    d.box("b1", 640, 95, 260, 46, "12 active  (long uploads)", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B")
    d.box("b2", 640, 210, 260, 46, "3 active  ← chosen", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True)
    d.box("b3", 640, 325, 260, 46, "9 active", fill="#FFFBEB", stroke="#FCD34D", color="#92400E")
    d.edge("new", "lb")
    d.edge("lb", "s1", dashed=True)
    d.edge("lb", "s2", "→ least busy", color=HOT, width=2.4)
    d.edge("lb", "s3", dashed=True)
    d.write(OUT)

    # 6. Hash-based routing -------------------------------------------------------------
    d = Diagram("algo-hashing", "Hash-based routing: same key, same server", 960, 470,
                "hash(key) picks the server, so a given client (or cache key) always lands in the same place.")
    d.node("ca", "laptop", 50, 90, "Client A\n49.36.10.7")
    d.node("cb", "laptop", 50, 220, "Client B\n103.5.88.21")
    d.node("cc", "mobile", 50, 350, "Client C\n157.4.2.90")
    d.node("lb", "hash", 300, 220, "LB computes\nhash(client IP) % 3")
    d.node("s0", "server", 640, 90, "Server 0")
    d.node("s1", "server", 640, 220, "Server 1")
    d.node("s2", "server", 640, 350, "Server 2")
    d.edge("ca", "lb")
    d.edge("cb", "lb")
    d.edge("cc", "lb")
    d.edge("lb", "s2", "A → 2", color=HOT)
    d.edge("lb", "s0", "B → 0", color="#7C3AED")
    d.edge("lb", "s1", "C → 1", color="#0891B2")
    d.box("warn", 740, 180, 200, 140, "Catch\nAdding a 4th server changes\n% 3 to % 4, so most\nclients move servers.\nConsistent hashing moves\nonly ~1/N of them.",
          fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=11)
    d.write(OUT)

    # 7. Health checks -----------------------------------------------------------------
    d = Diagram("health-checks", "Health checks: how the LB finds broken servers", 960, 450,
                "Every few seconds the LB probes each server. Fail N in a row: out. Pass M in a row: back in.")
    d.node("lb", "lb", 120, 190, "Load balancer\nprobe every 10 s")
    d.node("s1", "server", 480, 80, "Server 1")
    d.node("s2", "server", 480, 190, "Server 2")
    d.node("s3", "server-down", 480, 300, "Server 3")
    d.edge("lb", "s1", "GET /health → 200 OK", color=GOOD)
    d.edge("lb", "s2", "GET /health → 200 OK", color=GOOD)
    d.edge("lb", "s3", "GET /health → 503 ×3", color=BAD, dashed=True)
    d.box("st1", 600, 85, 320, 46, "HEALTHY: receives traffic", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True)
    d.box("st2", 600, 195, 320, 46, "HEALTHY: receives traffic", fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True)
    d.box("st3", 600, 305, 320, 46, "UNHEALTHY: removed until it passes again", fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True)
    d.write(OUT)

    # 8. Making the load balancer itself highly available --------------------------------
    d = Diagram("lb-high-availability", "Removing the load balancer as a single point of failure", 960, 460,
                "Two LBs share one virtual IP. If the active one dies, the standby takes the IP over in seconds.")
    d.node("u", "users", 60, 190, "Users")
    d.box("vip", 220, 195, 150, 50, "Virtual IP\n203.0.113.10", fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.node("lb1", "lb", 470, 100, "LB 1 (active)")
    d.node("lb2", "lb", 470, 300, "LB 2 (standby)")
    d.node("s1", "server", 760, 100, "Server 1")
    d.node("s2", "server", 760, 200, "Server 2")
    d.node("s3", "server", 760, 300, "Server 3")
    d.edge("u", "vip")
    d.edge("vip", "lb1", "owns the VIP", color=GOOD)
    d.edge("vip", "lb2", "takes over on failure", dashed=True)
    d.edge("lb1", "lb2", "heartbeat\n(VRRP / keepalived)", both=True, dashed=True, color="#7C3AED")
    for s in ("s1", "s2", "s3"):
        d.edge("lb1", s)
    d.note(480, 440, "Cloud load balancers (AWS ALB/NLB, GCP LB) do this for you across availability zones.",
           anchor="middle", color="#64748B")
    d.write(OUT)

    # 9. Sticky sessions vs shared session store -------------------------------------------
    d = Diagram("sticky-sessions", "Sticky sessions vs a shared session store", 1000, 470,
                "Pinning users to one server works, but storing sessions outside the servers scales better.")
    d.group("st", "panel", 30, 75, 450, 360, "Sticky sessions (session affinity)")
    d.node("u1", "user", 60, 215, "User\ncookie: SRV=B")
    d.node("lb1", "lb", 200, 215, "LB reads\nthe cookie")
    d.node("a", "server", 380, 105, "Server A")
    d.node("b", "server", 380, 215, "Server B\nholds the session")
    d.node("c", "server", 380, 335, "Server C")
    d.edge("u1", "lb1")
    d.edge("lb1", "b", "always B", color=HOT, width=2.2)
    d.edge("lb1", "a", dashed=True)
    d.edge("lb1", "c", dashed=True)
    d.group("ext", "panel", 520, 75, 450, 360, "Stateless servers + shared store")
    d.node("u2", "user", 550, 215, "User\ncookie: sid=8f2…")
    d.node("lb2", "lb", 680, 215, "LB: any\nalgorithm")
    d.node("x", "server", 820, 105, "Server A")
    d.node("y", "server", 820, 325, "Server B")
    d.node("redis", "cache", 900, 215, "Redis\nsessions")
    d.edge("u2", "lb2")
    d.edge("lb2", "x")
    d.edge("lb2", "y")
    d.edge("x", "redis", dashed=True)
    d.edge("y", "redis", dashed=True)
    d.write(OUT)

    # 10. Global load balancing ---------------------------------------------------------
    d = Diagram("global-load-balancing", "Global load balancing across regions", 1000, 520,
                "A global layer (GeoDNS or anycast) picks the region; a regional LB picks the server.")
    d.node("eu", "users", 50, 80, "Users in Europe")
    d.node("as", "users", 50, 230, "Users in Asia")
    d.node("us", "users", 50, 380, "Users in the US")
    d.node("glb", "internet", 290, 230, "Global LB\n(GeoDNS / anycast)\n+ health checks", size=64)
    d.group("r1", "region", 520, 60, 440, 120, "Region: Frankfurt")
    d.node("lb1", "lb", 580, 85, "Regional LB")
    d.node("f1", "server", 820, 85, "Servers")
    d.group("r2", "region", 520, 205, 440, 120, "Region: Mumbai")
    d.node("lb2", "lb", 580, 230, "Regional LB")
    d.node("f2", "server", 820, 230, "Servers")
    d.group("r3", "secure", 520, 350, 440, 120, "Region: Virginia (DOWN)")
    d.node("lb3", "lb", 580, 375, "Regional LB")
    d.node("f3", "server-down", 820, 375, "Servers")
    d.edge("eu", "glb")
    d.edge("as", "glb")
    d.edge("us", "glb")
    d.edge("glb", "lb1", "EU → Frankfurt")
    d.edge("glb", "lb2", "Asia + US → Mumbai\n(failover)", color=HOT)
    d.edge("glb", "lb3", "health check fails", dashed=True, color=BAD)
    d.edge("lb1", "f1")
    d.edge("lb2", "f2")
    d.edge("lb3", "f3", dashed=True)
    d.write(OUT)

    # 11. CDN, gateway, LB in one request path ------------------------------------------
    d = Diagram("edge-to-service", "Where each kind of proxy sits on a request's path", 1000, 360,
                "They are all reverse proxies. What differs is the job each one is responsible for.")
    d.node("u", "laptop", 40, 150, "Client")
    d.node("cdn", "edge", 210, 150, "CDN\ncache, TLS, DDoS")
    d.node("gw", "gateway", 410, 150, "API gateway\nauth, rate limits,\nrouting by API")
    d.node("lb", "lb", 620, 150, "Load balancer\nspread + health checks")
    d.group("svc", "net", 780, 70, 190, 250, "Service replicas")
    d.node("s1", "server", 847, 100, "Replica 1")
    d.node("s2", "server", 847, 220, "Replica 2")
    d.edge("u", "cdn")
    d.edge("cdn", "gw", "cache miss /\ndynamic call")
    d.edge("gw", "lb")
    d.edge("lb", "s1")
    d.edge("lb", "s2")
    d.write(OUT)


def build(OUT):
    _build(OUT)
    import load_balancing_basics
    load_balancing_basics.build(OUT)
    load_balancing_basics.extras(OUT)
