"""Diagrams for Networking/ (chapter 2)."""
from gen import Diagram

CHAPTER_DIR = "Networking"


def _build(OUT):
    # 1. The journey of a request ------------------------------------------------
    d = Diagram("request-journey", "What happens when you open https://example.com", 1000, 470,
                "Name → IP, then a connection, then encryption, then the actual request.")
    d.group("home", "panel", 30, 110, 290, 230, "Your home network")
    d.node("laptop", "laptop", 70, 190, "Browser\n192.168.1.20")
    d.node("router", "router", 220, 190, "Home router (NAT)\npublic IP 49.x.x.x")
    d.node("dns", "dns", 440, 80, "DNS resolver")
    d.node("net", "internet", 440, 250, "Internet\n(ISP routers)")
    d.group("dc", "net", 600, 110, 370, 230, "Data centre / cloud")
    d.node("lb", "lb", 650, 190, "Load balancer\n93.184.x.x:443")
    d.node("app", "server", 840, 190, "Web server")
    d.edge("router", "dns", "① DNS: name → IP")
    d.edge("laptop", "router")
    d.edge("router", "net")
    d.edge("net", "lb", "② TCP  ③ TLS  ④ HTTP")
    d.edge("lb", "app")
    d.note(500, 400, "① resolve name  →  ② TCP 3-way handshake  →  ③ TLS handshake  →  ④ HTTP request  →  ⑤ response rendered",
           color="#334155", anchor="middle", weight="bold")
    d.note(500, 425, "Typical first visit: 3–4 network round trips before the first byte of the page arrives",
           color="#64748B", anchor="middle")
    d.write(OUT)

    # 2. TLS termination ------------------------------------------------------------
    d = Diagram("tls-termination", "TLS termination at the load balancer", 960, 420,
                "Encrypt on the public internet; decrypt once at the edge; optionally re-encrypt inside.")
    d.node("client", "laptop", 50, 190, "Client")
    d.group("pub", "internet", 160, 110, 220, 230, "Public internet")
    d.node("lock", "lock", 242, 190, "Encrypted\n(TLS 1.3)")
    d.node("lb", "lb", 460, 190, "Load balancer\nholds the certificate")
    d.node("cert", "cert", 470, 80, "Certificate\n+ private key", size=40)
    d.group("priv", "net", 590, 90, 340, 270, "Private network (VPC)")
    d.node("a1", "server", 680, 130, "App 1")
    d.node("a2", "server", 680, 250, "App 2")
    d.node("a3", "server", 840, 190, "App 3")
    d.edge("client", "lock", "HTTPS")
    d.edge("lock", "lb")
    d.edge("cert", "lb", dashed=True)
    d.edge("lb", "a1", "HTTP or\nre-encrypted")
    d.edge("lb", "a2")
    d.edge("lb", "a3")
    d.write(OUT)

    # 3. DNS resolution -------------------------------------------------------------
    d = Diagram("dns-resolution", "How DNS resolves www.example.com", 960, 500,
                "The recursive resolver does the legwork and caches every answer for its TTL.")
    d.node("laptop", "laptop", 50, 220, "Browser + OS\n(stub resolver, cache)")
    d.node("res", "dns", 330, 220, "Recursive resolver\n(ISP, 1.1.1.1, 8.8.8.8)")
    d.node("root", "server", 700, 80, "Root server  ( . )")
    d.node("tld", "server", 700, 220, "TLD server  ( .com )")
    d.node("auth", "server", 700, 360, "Authoritative server\n(ns1.example.com)")
    d.edge("laptop", "res", "① where is\nwww.example.com?\n⑤ 93.184.215.14", both=True)
    d.edge("res", "root", "② → ask .com", both=True)
    d.edge("res", "tld", "③ → ask ns1.example.com", both=True)
    d.edge("res", "auth", "④ → A 93.184.215.14", both=True)
    d.note(480, 475, "Caches at every hop (browser → OS → resolver) mean most lookups never get past step ①.",
           color="#64748B", anchor="middle")
    d.write(OUT)

    # 4. DNS-based global routing (AWS flavoured) -------------------------------------
    d = Diagram("dns-geo-routing", "DNS as a global traffic director", 960, 480,
                "Latency- or geo-based routing sends each user to the nearest healthy region.")
    d.node("in", "users", 60, 110, "Users in India")
    d.node("us", "users", 60, 320, "Users in the US")
    d.node("r53", "route53", 330, 215, "Route 53\nlatency routing\n+ health checks")
    d.group("mum", "region", 580, 70, 340, 150, "Region: ap-south-1 (Mumbai)")
    d.node("lb1", "elb", 640, 110, "ALB")
    d.node("ec1", "ec2", 820, 110, "App fleet")
    d.group("va", "region", 580, 280, 340, 150, "Region: us-east-1 (Virginia)")
    d.node("lb2", "elb", 640, 320, "ALB")
    d.node("ec2b", "ec2", 820, 320, "App fleet")
    d.edge("in", "r53", "lookup")
    d.edge("us", "r53", "lookup")
    d.edge("r53", "lb1", "→ Mumbai IP")
    d.edge("r53", "lb2", "→ Virginia IP")
    d.edge("lb1", "ec1")
    d.edge("lb2", "ec2b")
    d.write(OUT)

    # 5. CDN ----------------------------------------------------------------------
    d = Diagram("cdn-edge", "How a CDN serves content from the edge", 980, 540,
                "Edges cache copies close to users. Only misses travel back to the origin.")
    d.node("u1", "mobile", 50, 110, "User in Delhi")
    d.node("u2", "laptop", 50, 250, "User in London")
    d.node("u3", "laptop", 50, 390, "User in São Paulo")
    d.group("cdn", "edge", 220, 72, 250, 420, "CDN edge locations (PoPs)")
    d.node("e1", "edge", 318, 110, "Mumbai PoP")
    d.node("e2", "edge", 318, 250, "London PoP")
    d.node("e3", "edge", 318, 390, "São Paulo PoP")
    d.group("orig", "panel", 640, 160, 310, 250, "Origin")
    d.node("s3", "s3", 690, 205, "Object storage\n(images, video, JS)")
    d.node("api", "server", 850, 205, "App servers\n(dynamic API)")
    d.edge("u1", "e1", "~10 ms")
    d.edge("u2", "e2", "~10 ms")
    d.edge("u3", "e3", "~15 ms")
    d.edge("e1", "orig", "cache MISS → fetch", dashed=True)
    d.edge("e3", "orig", dashed=True)
    d.note(555, 275, "cache HIT:\nserved from\nthe edge", color="#0E7490", anchor="middle", weight="bold")
    d.note(490, 522, "Without a CDN, every request from Delhi or São Paulo would make a 150–250 ms round trip to the origin.",
           color="#64748B", anchor="middle")
    d.write(OUT)

    # 6. Forward vs reverse proxy -----------------------------------------------------
    d = Diagram("forward-vs-reverse-proxy", "Forward proxy vs reverse proxy", 1000, 470,
                "Same idea, a middleman, but protecting opposite sides.")
    d.group("fwd", "panel", 30, 80, 460, 350, "Forward proxy: acts for CLIENTS")
    d.node("c1", "laptop", 60, 130, "Employee 1")
    d.node("c2", "laptop", 60, 290, "Employee 2")
    d.node("fp", "proxy", 200, 210, "Forward proxy\n(filter, cache, hide IP)")
    d.node("inet", "internet", 380, 210, "Any website")
    d.edge("c1", "fp")
    d.edge("c2", "fp")
    d.edge("fp", "inet", "site sees the\nproxy's IP")
    d.group("rev", "panel", 510, 80, 460, 350, "Reverse proxy: acts for SERVERS")
    d.node("u", "users", 540, 210, "Internet users")
    d.node("rp", "proxy", 690, 210, "Reverse proxy\n(Nginx, Envoy)")
    d.node("s1", "server", 870, 130, "Server A")
    d.node("s2", "server", 870, 290, "Server B")
    d.edge("u", "rp", "users see only\nthe proxy")
    d.edge("rp", "s1")
    d.edge("rp", "s2")
    d.write(OUT)

    # 7. API gateway ---------------------------------------------------------------
    d = Diagram("api-gateway", "API gateway: one front door for many services", 1000, 520,
                "Cross-cutting concerns live in the gateway so services can focus on business logic.")
    d.node("web", "browser", 50, 90, "Web app")
    d.node("mob", "mobile", 50, 230, "Mobile app")
    d.node("ptn", "server", 50, 370, "Partner API\nclient")
    d.node("gw", "gateway", 330, 220, "API Gateway", size=72)
    d.note(366, 345, "auth · rate limiting · routing\nTLS · caching · logging\nrequest/response transforms",
           color="#9D174D", anchor="middle")
    d.node("auth", "shield", 370, 70, "Auth service\n(validates tokens)", size=48)
    d.group("svc", "net", 600, 60, 370, 420, "Internal services")
    d.node("s1", "app", 660, 100, "/users → User service")
    d.node("s2", "app", 660, 240, "/orders → Order service")
    d.node("s3", "app", 660, 380, "/pay → Payment service")
    d.edge("web", "gw")
    d.edge("mob", "gw")
    d.edge("ptn", "gw")
    d.edge("gw", "auth", dashed=True)
    d.edge("gw", "s1")
    d.edge("gw", "s2")
    d.edge("gw", "s3")
    d.write(OUT)

    # 8. Scaling WebSockets --------------------------------------------------------
    d = Diagram("websocket-scaling", "Scaling WebSockets: connection servers + pub/sub", 1000, 520,
                "Each user is connected to ONE gateway server, so messages are fanned out through a broker.")
    d.node("a", "mobile", 50, 90, "Anna")
    d.node("b", "laptop", 50, 240, "Allen")
    d.node("c", "mobile", 50, 390, "Jerome")
    d.node("lb", "lb", 230, 240, "L4 load balancer\n(long-lived TCP)")
    d.group("ws", "net", 400, 60, 200, 420, "WebSocket gateways")
    d.node("w1", "server", 472, 110, "WS server 1\n(Anna, Allen)")
    d.node("w2", "server", 472, 330, "WS server 2\n(Jerome)")
    d.node("ps", "queue", 700, 220, "Pub/Sub broker\n(Redis, Kafka)")
    d.node("chat", "app", 880, 120, "Chat service")
    d.node("db", "db", 880, 330, "Message store")
    d.edge("a", "lb", both=True)
    d.edge("b", "lb", both=True)
    d.edge("c", "lb", both=True)
    d.edge("lb", "w1", both=True)
    d.edge("lb", "w2", both=True)
    d.edge("w1", "ps", "publish /\nsubscribe", both=True)
    d.edge("w2", "ps", both=True)
    d.edge("ps", "chat", both=True)
    d.edge("chat", "db")
    d.write(OUT)


def build(OUT):
    _build(OUT)
    import networking_basics
    networking_basics.build(OUT)
    networking_basics.extras(OUT)
