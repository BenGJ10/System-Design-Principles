"""Beginner 'fundamentals' diagrams for Networking/ (chapter 2). Built from networking.py."""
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
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=11)
CHIP = dict(fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True, size=11)


def lanes(d, prefix, x0, title, kind, left, right, rows, result, style, top=75, height=420, result_h=90):
    """Two lifelines (left/right) with horizontal message arrows; time flows down."""
    d.group(prefix, kind, x0, top, 455, height, title)
    ax, bx = x0 + 70, x0 + 385
    d.box(prefix + "A", ax - 55, top + 30, 110, 36, left, fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True)
    d.box(prefix + "B", bx - 60, top + 30, 120, 36, right, fill="#ECFDF5", stroke="#6EE7B7", color="#065F46", header=True)
    end = top + height - result_h - 35
    d.box(prefix + "Ae", ax - 1, end, 2, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.box(prefix + "Be", bx - 1, end, 2, 2, "", fill="#94A3B8", stroke="#94A3B8")
    d.edge(prefix + "A", prefix + "Ae", arrow=False, dashed=True, color="#CBD5E1")
    d.edge(prefix + "B", prefix + "Be", arrow=False, dashed=True, color="#CBD5E1")
    for k, (label, frm, to, color, dashed, y) in enumerate(rows):
        fx = ax if frm == "A" else bx
        if to == "A":
            tx = ax
        elif to == "B":
            tx = bx
        elif to == "XB":
            tx = bx - 90
        else:
            tx = ax + 90
        d.box(f"{prefix}f{k}", fx - 1, y - 1, 2, 2, "", fill=color, stroke=color)
        if to in ("XA", "XB"):
            d.box(f"{prefix}t{k}", tx - 36, y - 13, 72, 26, "✕ lost", fill="#FEF2F2", stroke="#FCA5A5",
                  color="#991B1B", header=True, size=11)
        else:
            d.box(f"{prefix}t{k}", tx - 1, y - 1, 2, 2, "", fill=color, stroke=color)
        d.edge(f"{prefix}f{k}", f"{prefix}t{k}", label, color=color, dashed=dashed)
    d.box(prefix + "r", x0 + 20, top + height - result_h - 20, 415, result_h, result, **style)


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("ip-and-ports", "IP address and port: a building and a flat number", 1000, 470,
                "The IP address gets a packet to the right machine. The port gets it to the right program on that machine.")
    d.box("env", 30, 120, 300, 110, "One packet (an envelope)\nto:    93.184.215.14 : 443\nfrom:  49.36.10.7 : 51514\n[ a piece of your request ]",
          fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=12, header=True)
    d.group("srv", "panel", 450, 80, 520, 260, "One server: IP address 93.184.215.14")
    d.box("p443", 475, 120, 210, 52, "port 443\nweb server (HTTPS)", **STEP)
    d.box("p5432", 475, 192, 210, 52, "port 5432\nPostgreSQL database", **STEP)
    d.box("p6379", 475, 264, 210, 52, "port 6379\nRedis cache", **STEP)
    d.box("why", 715, 120, 230, 196, "Same address, different doors\nEvery program that accepts\nconnections listens on its own\nport. The machine reads the\nport number and hands the\npacket to that program.", **INFO)
    d.edge("env", "p443", "delivered to :443", color=BLUE, width=2)
    d.box("k1", 30, 370, 300, 72, "IP address = the building\nfinds the right machine", **BLUEBOX)
    d.box("k2", 350, 370, 300, 72, "Port = the flat number\nfinds the right program", **WARN)
    d.box("k3", 670, 370, 300, 72, "Packet = one envelope\nbig messages are split into many", **OKBOX)
    d.write(OUT)

    d = Diagram("packet-journey", "A request's journey: from Ben's laptop to the server", 1000, 480,
                "The message is cut into numbered packets. Routers pass each one along, and the server puts them back together.")
    d.note(40, 100, "Ben's request, cut into packets:", size=12, color=GREY)
    for i in range(4):
        d.box(f"s{i}", 230 + i * 36, 84, 30, 24, str(i + 1), **CHIP)
    d.note(960, 100, "reassembled in order", size=12, color=GREY, anchor="end")
    for i in range(4):
        d.box(f"e{i}", 680 + i * 36, 84, 30, 24, str(i + 1), **CHIP)
    d.node("laptop", "laptop", 40, 170, "Ben's laptop\n192.168.1.20 (private)")
    d.node("home", "router", 230, 170, "Home Wi-Fi router\nNAT → 49.36.10.7")
    d.node("isp", "internet", 420, 170, "ISP + internet")
    d.node("r1", "router", 610, 150, "Router")
    d.node("r2", "router", 610, 250, "Router")
    d.node("srv", "server", 870, 170, "Server\n93.184.215.14")
    d.edge("laptop", "home", color=BLUE)
    d.edge("home", "isp", color=BLUE)
    d.edge("isp", "r1", "1, 3", color=BLUE)
    d.edge("isp", "r2", "2, 4", color=BLUE)
    d.edge("r1", "srv", color=BLUE)
    d.edge("r2", "srv", color=BLUE)
    d.box("b1", 30, 360, 300, 90, "1. Split\nThe message is cut into packets\nof up to ~1,500 bytes, each with\nthe destination IP on it.", **BLUEBOX)
    d.box("b2", 350, 360, 300, 90, "2. Routed\nEach router reads the destination IP\nand passes the packet one hop closer.\nPackets may take different paths.", **WARN)
    d.box("b3", 670, 360, 300, 90, "3. Reassembled\nTCP on the server puts them back in\norder and asks again for any packet\nthat got lost.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("encapsulation-nesting", "Layers wrap each other like envelopes", 1000, 470,
                "Each layer adds its own header around the data from the layer above. The receiver opens them in reverse.")
    d.group("l2", "edge", 30, 80, 940, 230, "Wi-Fi / Ethernet frame (L2): gets it to the next device")
    d.box("h2", 50, 120, 150, 170, "Frame header\nhardware (MAC)\naddress of the\nnext device", **INFO)
    d.group("l3", "net", 220, 110, 640, 190, "IP packet (L3): gets it across the internet")
    d.box("h3", 240, 150, 165, 130, "IP header\nfrom 192.168.1.20\nto 93.184.215.14", **INFO)
    d.group("l4", "asg", 420, 140, 425, 150, "TCP segment (L4): right program, in order")
    d.box("h4", 440, 180, 150, 95, "TCP header\nport 51514 → 443\nsegment no. 1", **INFO)
    d.box("data", 605, 180, 225, 95, "HTTP data (L7)\nGET /index.html\nHost: example.com", **CODE)
    d.box("tr", 875, 120, 80, 170, "check-\nsum\n(spot\ndamage)", fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", size=11)
    d.note(30, 345, "The post-office version:", size=12, color=GREY, weight="bold")
    d.box("a1", 30, 360, 215, 80, "The letter\nwhat you want to say\n(HTTP)", **STEP)
    d.box("a2", 272, 360, 215, 80, "Inner envelope\nwhich flat: the port\n(TCP)", **STEP)
    d.box("a3", 514, 360, 215, 80, "Outer envelope\nwhich building: the IP\n(IP)", **STEP)
    d.box("a4", 756, 360, 215, 80, "Courier's bag\nonly to the next stop\n(Wi-Fi / Ethernet)", **STEP)
    d.edge("a1", "a2")
    d.edge("a2", "a3")
    d.edge("a3", "a4")
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("tcp-vs-udp-delivery", "TCP vs UDP when a packet gets lost", 1000, 530,
                "TCP notices the gap and sends packet 3 again, so the app gets everything in order. UDP just moves on.")
    lanes(d, "t", 30, "TCP: like a tracked courier", "panel", "Sender", "Receiver",
          [("packet 1", "A", "B", BLUE, False, 165), ("packet 2", "A", "B", BLUE, False, 205),
           ("packet 3", "A", "XB", BLUE, False, 245), ("packet 4 (held back)", "A", "B", BLUE, False, 285),
           ("ACK: got 1, 2, 4; missing 3", "B", "A", GOOD, False, 325), ("packet 3, sent again", "A", "B", HOT, False, 365)],
          "App receives: 1 2 3 4\nComplete and in order, but packet 4 had\nto wait for the resend (a little slower).", OKBOX,
          height=430, result_h=80)
    lanes(d, "u", 515, "UDP: like shouting across a room", "panel", "Sender", "Receiver",
          [("packet 1", "A", "B", BLUE, False, 165), ("packet 2", "A", "B", BLUE, False, 205),
           ("packet 3", "A", "XB", BLUE, False, 245), ("packet 4", "A", "B", BLUE, False, 285)],
          "App receives: 1 2 _ 4\nNo waiting, no resend. Fine for a video call\n(one dropped frame); bad for a bank transfer.", WARN,
          height=430, result_h=80)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("http-vs-https", "HTTP vs HTTPS on public Wi-Fi", 1000, 520,
                "Without TLS, anyone on the same network can read (or change) what you send. With TLS they only see scrambled bytes.")
    for p, x0, title, kind, label, color, seen, style in [
        ("h", 30, "HTTP: sent as plain text", "secure", "plain text", BAD,
         "What the other person sees:\nPOST /login\nemail=ben@x.com&password=hunter2", BADBOX),
        ("s", 515, "HTTPS: HTTP inside an encrypted TLS tunnel", "panel", "encrypted (TLS)", GOOD,
         "What the other person sees:\n17 03 03 00 4a 9f c2 e1 7b 05 d8 ...\n(scrambled; useless without the keys)", OKBOX)]:
        d.group(p, kind, x0, 75, 455, 420, title)
        d.node(p + "l", "laptop", x0 + 30, 125, "Ben's laptop")
        d.node(p + "w", "router", x0 + 200, 125, "Café Wi-Fi")
        d.node(p + "s", "server", x0 + 365, 125, "Shop server")
        d.node(p + "e", "user", x0 + 200, 260, "Someone else on\nthe same Wi-Fi")
        d.edge(p + "l", p + "w", label, color=color)
        d.edge(p + "w", p + "s", color=color)
        d.edge(p + "w", p + "e", "listens in", color=BAD, dashed=True)
        d.box(p + "x", x0 + 20, 375, 415, 95, seen, **style)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("dns-lookup-caches", "How a name becomes an IP address", 1000, 470,
                "Read a domain right to left. Your computer checks the nearest cache first and only asks further away on a miss.")
    d.box("n1", 210, 85, 120, 44, "www", **STEP)
    d.box("n2", 345, 85, 160, 44, "example", **STEP)
    d.box("n3", 520, 85, 100, 44, "com", **STEP)
    d.box("n4", 635, 85, 60, 44, ".", **STEP)
    d.note(270, 152, "host name\n(you choose it)", size=11, anchor="middle")
    d.note(425, 152, "the name you buy\n(from a registrar)", size=11, anchor="middle")
    d.note(570, 152, "top-level\ndomain", size=11, anchor="middle")
    d.note(665, 152, "root", size=11, anchor="middle")
    d.box("c1", 30, 215, 200, 95, "1. Browser cache\nvisited this site recently?\n~0 ms", **STEP)
    d.box("c2", 277, 215, 200, 95, "2. Operating system\nits own cache + hosts file\n~0 ms", **STEP)
    d.box("c3", 524, 215, 200, 95, "3. DNS resolver\nyour ISP, 8.8.8.8 or 1.1.1.1\nshared cache · ~1–20 ms", **STEP)
    d.box("c4", 771, 215, 200, 95, "4. Ask the DNS servers\nroot → .com → example.com\n~20–100+ ms", **STEP)
    d.edge("c1", "c2", "miss", color=HOT)
    d.edge("c2", "c3", "miss", color=HOT)
    d.edge("c3", "c4", "miss", color=HOT)
    d.box("ans", 30, 345, 940, 90, "The answer\nwww.example.com → 93.184.215.14, valid for 300 seconds (the TTL).\nEvery cache on the way back keeps a copy until the TTL runs out, so the next lookup stops at step 1, 2 or 3.",
          **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("cdn-near-vs-far", "Why distance matters, and what a CDN changes", 1000, 450,
                "Light in fibre is fast but not instant: India to the US and back takes ~200 ms. A CDN keeps copies close to users.")
    d.group("far", "secure", 30, 75, 455, 230, "Without a CDN: every request crosses the world")
    d.node("fu", "user", 70, 150, "Pavan (Mumbai)")
    d.node("fo", "server", 370, 150, "Your server\n(Virginia, USA)")
    d.edge("fu", "fo", "~200 ms per round trip", color=BAD, both=True)
    d.group("near", "panel", 515, 75, 455, 230, "With a CDN: copies wait nearby")
    d.node("nu", "user", 545, 150, "Pavan (Mumbai)")
    d.node("ne", "edge", 715, 150, "CDN edge\n(Mumbai)")
    d.node("no", "server", 885, 150, "Your server\n(Virginia)")
    d.edge("nu", "ne", "~10 ms", color=GOOD, both=True)
    d.edge("ne", "no", "only on a miss", color=GREY, dashed=True)
    d.box("fb", 30, 330, 455, 90, "Slow for far-away users\nEvery image, script and video comes from one\nplace, and all that traffic hits your servers.", **BADBOX)
    d.box("nb", 515, 330, 455, 90, "Fast everywhere\nMost requests are answered by the edge. Your\nserver only sees the first request for each file.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("what-is-a-proxy", "A proxy is a middleman", 1000, 450,
                "The client talks to the proxy, and the proxy talks to the server. Each side only sees the proxy.")
    d.node("c", "user", 70, 120, "Ben")
    d.node("p", "proxy", 470, 120, "Proxy", size=60)
    d.node("s", "server", 870, 120, "Server")
    d.edge("c", "p", "1. request", color=BLUE)
    d.edge("p", "s", "2. passes it on (or not)", color=BLUE)
    d.box("can", 360, 215, 280, 70, "On the way it can\ncheck · change · cache · log · block", **INFO)
    d.box("fw", 30, 320, 455, 100, "Forward proxy = your assistant\nworks for the clients. It makes calls on your behalf,\nso the website sees the assistant, not you.\n(office web filters, VPN-style privacy proxies)", **BLUEBOX)
    d.box("rv", 515, 320, 455, 100, "Reverse proxy = a company's receptionist\nworks for the servers. Callers never see which employee\nhelps them, or how many there are.\n(Nginx, load balancers, CDNs)", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("gateway-front-door", "Why apps put one front door in front of many services", 1000, 540,
                "With many microservices, every client would need to know every address and every service would repeat the same checks.")
    svcs = [("u", "Users"), ("o", "Orders"), ("p", "Payments"), ("s", "Search")]
    d.group("a", "secure", 30, 75, 455, 330, "Without a gateway")
    d.node("aa", "mobile", 60, 215, "Mobile app")
    for i, (k, name) in enumerate(svcs):
        d.node("a" + k, "app", 380, 100 + i * 75, name, size=44)
        d.edge("aa", "a" + k, color=GREY)
    d.group("b", "panel", 515, 75, 455, 330, "With an API gateway")
    d.node("ba", "mobile", 540, 215, "Mobile app")
    d.node("bg", "gateway", 690, 215, "API gateway")
    for i, (k, name) in enumerate(svcs):
        d.node("b" + k, "app", 880, 100 + i * 75, name, size=44)
        d.edge("bg", "b" + k, color=GREY)
    d.edge("ba", "bg", "one address", color=BLUE)
    d.box("ab", 30, 425, 455, 90, "Messy\nThe app must know 4 addresses. Each service\nchecks logins, limits abuse and logs on its own,\nslightly differently.", **BADBOX)
    d.box("bb", 515, 425, 455, 90, "Tidy\nOne address for clients. The gateway checks the\nlogin, rate-limits and logs once, then routes each\nrequest to the right service.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("serialization", "Serialization: turning an object into bytes and back", 1000, 430,
                "A network only carries bytes. Both sides must agree on the format, and that agreement is a big part of an API style.")
    d.box("obj", 30, 140, 210, 100, "In Java (sender)\nOrder order;\norder.id    = 901;\norder.total = 1200;", **CODE)
    d.box("js", 380, 90, 260, 70, 'JSON (text) · 23 bytes\n{"id":901,"total":1200}', **CODE)
    d.box("pb", 380, 220, 260, 70, "Protobuf (binary) · 6 bytes\n08 85 07 10 B0 09", **CODE)
    d.box("out", 780, 140, 190, 100, "In Python (receiver)\n{'id': 901,\n 'total': 1200}", **CODE)
    d.edge("obj", "js", "serialize", color=BLUE)
    d.edge("obj", "pb", "serialize", color=BLUE)
    d.edge("js", "out", "deserialize", color=GOOD)
    d.edge("pb", "out", "deserialize", color=GOOD)
    d.box("k1", 30, 320, 455, 80, "REST and GraphQL usually send JSON\nEasy to read in logs and a browser; any language\ncan parse it. Bigger and slower to parse.", **BLUEBOX)
    d.box("k2", 515, 320, 455, 80, "gRPC sends Protobuf\nSmaller and faster, but both sides need the schema\n(the .proto file) to make sense of the bytes.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("rest-resources", "REST: URLs are nouns, HTTP methods are verbs", 1000, 470,
                "Name the things (resources) in the URL and use the method to say what to do with them.")
    d.box("tree", 30, 90, 360, 250, "Resources (nouns)\n/users                  all users\n└─ /users/42            one user (Ben)\n   └─ /users/42/orders  Ben's orders\n/orders                 all orders\n└─ /orders/901          one order",
          fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", mono=True, header=True, align="left", size=12)
    d.box("verbs", 420, 90, 550, 250, "Method  URL                  Meaning\nGET     /users/42            read user 42\nPOST    /users               create a new user\nPATCH   /users/42            change some fields\nPUT     /users/42            replace the whole user\nDELETE  /users/42            remove user 42\nGET     /users/42/orders     list Ben's orders\nGET     /orders?status=paid  list, with a filter",
          fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, header=False, align="left", size=12)
    d.box("bad", 30, 370, 455, 70, "Avoid verbs in URLs\nGET /getUser?id=42 · POST /createOrder · /deleteUser/42", **BADBOX)
    d.box("good", 515, 370, 455, 70, "Prefer\nGET /users/42 · POST /orders · DELETE /users/42", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("polling-vs-push", "Polling vs push: who starts the conversation?", 1000, 530,
                "HTTP only lets the client ask. For live updates you either ask again and again, or keep a connection open so the server can speak first.")
    lanes(d, "p", 30, "Polling: the app keeps asking", "panel", "Anna's app", "Server",
          [("anything new?", "A", "B", BLUE, False, 165), ("no", "B", "A", GREY, True, 195),
           ("anything new?", "A", "B", BLUE, False, 235), ("no", "B", "A", GREY, True, 265),
           ("anything new?", "A", "B", BLUE, False, 305), ("yes: 1 message", "B", "A", GOOD, False, 335)],
          "Simple, but wasteful and late\nMost requests return nothing, and a message can\nwait up to one polling interval before it is seen.", WARN,
          height=430, result_h=80)
    lanes(d, "q", 515, "Push: WebSocket or SSE", "panel", "Anna's app", "Server",
          [("open one long-lived connection", "A", "B", BLUE, False, 165), ("connected", "B", "A", GREY, True, 195),
           ("new message from Allen", "B", "A", GOOD, False, 265), ("new message from Jerome", "B", "A", GOOD, False, 335)],
          "Instant and efficient\nNo empty requests; the server sends the moment\nsomething happens. Costs: open connections to manage.", OKBOX,
          height=430, result_h=80)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 12
    d = Diagram("works-on-my-machine", "\"It works on my machine\": the problem containers solve", 1000, 470,
                "An app depends on more than its code: language version, libraries, settings. A container image packs them all together.")
    d.group("a", "secure", 30, 75, 455, 360, "Without containers")
    d.box("al", 55, 120, 405, 85, "Ben's laptop\nPython 3.12 · libssl 3 · ffmpeg 6\n✓ the app works", **OKBOX)
    d.box("as", 55, 300, 405, 85, "Production server\nPython 3.8 · libssl 1.1 · no ffmpeg\n✗ the same code crashes", **BADBOX)
    d.edge("al", "as", "copy only the code", color=BAD)
    d.group("b", "panel", 515, 75, 455, 360, "With a container image")
    d.box("img", 600, 110, 285, 95, "image: shop-api:1.4\napp code + Python 3.12\n+ libssl 3 + ffmpeg 6 + settings", **CODE)
    d.box("b1", 535, 300, 130, 85, "Laptop\n✓ works", **OKBOX)
    d.box("b2", 677, 300, 130, 85, "Test server\n✓ works", **OKBOX)
    d.box("b3", 819, 300, 130, 85, "Production\n✓ works", **OKBOX)
    d.edge("img", "b1", color=GOOD)
    d.edge("img", "b2", "the same image", color=GOOD)
    d.edge("img", "b3", color=GOOD)
    d.write(OUT)


def extras(OUT):
    # ---------------------------------------------------------------- TCP vs UDP: head-of-line blocking
    d = Diagram("hol-blocking", "Head-of-line blocking: HTTP/2 over TCP vs HTTP/3 over QUIC", 1000, 440,
                "Three files download over one connection. Packet 2 of the image is lost. Who has to wait for the resend?")
    wait = dict(fill="#FFFBEB", stroke="#F59E0B", color="#78350F", header=True, size=11)
    got = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, size=11)
    lost = dict(fill="#FEF2F2", stroke="#DC2626", color="#991B1B", header=True, size=11)
    for k, x0, title, kind, all_wait, summary, st in [
        ("t", 30, "HTTP/2 over TCP: one lost packet stalls every stream", "secure", True,
         "TCP delivers bytes strictly in order, so everything\nafter the lost packet waits, even CSS and JS.", BADBOX),
        ("q", 515, "HTTP/3 over QUIC: only the affected stream waits", "panel", False,
         "QUIC orders each stream separately, so CSS and JS\nare delivered while only the image waits.", OKBOX)]:
        d.group(k, kind, x0, 75, 455, 330, title)
        for r, name in enumerate(["style.css", "app.js", "photo.jpg"]):
            y = 120 + r * 60
            d.note(x0 + 20, y + 23, name, size=12, color="#0F172A", weight="bold")
            for i in range(4):
                if name == "photo.jpg" and i == 1:
                    st_, t = lost, "✕ lost"
                elif i >= 2 and (all_wait or name == "photo.jpg"):
                    st_, t = wait, "waiting"
                else:
                    st_, t = got, f"pkt {i + 1} ✓"
                d.box(f"{k}{r}{i}", x0 + 110 + i * 82, y, 72, 36, t, **st_)
        d.box(k + "s", x0 + 20, 315, 415, 70, summary, **st)
    d.write(OUT)

    # ---------------------------------------------------------------- API styles: REST vs GraphQL
    d = Diagram("rest-vs-graphql", "Loading Ben's profile screen: REST vs GraphQL", 1000, 500,
                "The screen needs Ben's name, his last 3 orders and their item names.")
    d.group("a", "panel", 30, 75, 455, 320, "REST: several round trips, extra fields")
    d.node("aa", "mobile", 55, 205, "App")
    for i, t in enumerate(["GET /users/42\n→ 20 fields (needs 1)", "GET /users/42/orders?limit=3\n→ 3 orders", "GET /orders/901/items  (×3)\n→ one call per order"]):
        d.box(f"ar{i}", 200, 110 + i * 92, 265, 66, t, fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", mono=True, header=True, align="left", size=11)
        d.edge("aa", f"ar{i}", color=BLUE)
    d.group("b", "panel", 515, 75, 455, 320, "GraphQL: one request, exactly the fields needed")
    d.node("ba", "mobile", 545, 105, "App")
    d.box("bq", 685, 110, 265, 46, "POST /graphql  (one call)", **STEP)
    d.box("bc", 685, 170, 265, 205, "query {\n  user(id: 42) {\n    name\n    orders(last: 3) {\n      total\n      items { name }\n    }\n  }\n}", **CODE)
    d.edge("ba", "bq", color=GOOD)
    d.box("av", 30, 415, 455, 60, "5 round trips; over-fetching (unused fields) and\nunder-fetching (more calls). Simple to cache.", **WARN)
    d.box("bv", 515, 415, 455, 60, "1 round trip, no wasted fields. The server must guard\nagainst expensive queries; HTTP caching is harder.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- REST: offset vs cursor pagination
    d = Diagram("offset-vs-cursor", "Pagination: offset vs cursor", 1000, 500,
                "Fetching page 3 of a feed (posts 41–60), newest first.")
    d.group("a", "secure", 30, 75, 455, 290, "Offset pagination")
    d.box("ac", 50, 110, 415, 70, "GET /posts?offset=40&limit=20\nSELECT … ORDER BY id DESC\nLIMIT 20 OFFSET 40", **CODE)
    d.box("ag", 50, 195, 415, 80, "rows 1–40: read, then thrown away", fill="#F1F5F9", stroke="#CBD5E1", color="#64748B", header=True, size=12, dashed=True)
    d.box("ar", 50, 285, 415, 60, "rows 41–60: returned", **dict(OKBOX, align="center"))
    d.group("b", "panel", 515, 75, 455, 290, "Cursor (keyset) pagination")
    d.box("bc", 535, 110, 415, 70, "GET /posts?after=61&limit=20\nSELECT … WHERE id < 61\nORDER BY id DESC LIMIT 20", **CODE)
    d.box("bi", 535, 195, 415, 80, "the index jumps straight to id 60", **dict(BLUEBOX, align="center"))
    d.box("br", 535, 285, 415, 60, "ids 60 … 41: returned", **dict(OKBOX, align="center"))
    d.box("av", 30, 385, 455, 90, "Easy, and you can jump to any page, but deep pages\nget slow (offset 100,000 reads 100,020 rows), and a\nnew post arriving between requests shifts everything:\nyou see one post twice.", **BADBOX)
    d.box("bv", 515, 385, 455, 90, "Same speed on page 1 or page 5,000, and new posts\ndon't shift anything. You can't jump to \"page 37\",\nonly to next/previous. The default for feeds and\nlarge lists.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- Virtualization: drawn stacks
    d = Diagram("vm-vs-container-stack", "What each approach stacks on the hardware", 1000, 490,
                "VMs each carry a whole operating system. Containers share the host's kernel and carry only the app and its libraries.")
    hw = dict(fill="#E2E8F0", stroke="#94A3B8", color="#0F172A", header=True, size=12)
    os_ = dict(fill="#DBEAFE", stroke="#60A5FA", color="#1E3A8A", header=True, size=12)
    guest = dict(fill="#EDE9FE", stroke="#A78BFA", color="#5B21B6", header=True, size=11)
    lib = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, size=11)
    app = dict(fill="#DCFCE7", stroke="#86EFAC", color="#166534", header=True, size=11)
    for k, x0, title, layers, cols in [
        ("v", 30, "Virtual machines", [("Hardware", hw), ("Hypervisor (on the host, or bare-metal)", os_)], [("Guest OS", guest), ("Libraries", lib), ("App", app)]),
        ("c", 515, "Containers", [("Hardware", hw), ("Host OS: one shared kernel", os_), ("Container runtime (containerd / Docker)", lib)], [("Libraries", lib), ("App", app)])]:
        d.group(k, "panel", x0, 75, 455, 320, title)
        y = 345
        for i, (t, st) in enumerate(layers):
            d.box(f"{k}l{i}", x0 + 20, y, 415, 36, t, **st)
            y -= 44
        for c, name in enumerate("ABC"):
            yy = y
            for j, (t, st) in enumerate(cols):
                d.box(f"{k}c{c}{j}", x0 + 20 + c * 142, yy, 131, 36, t + (f" {name}" if t == "App" else ""), **st)
                yy -= 44
    d.box("vk", 30, 410, 455, 60, "Strong isolation (separate kernels), but each VM needs\nGBs of memory and takes a minute or so to boot.", **WARN)
    d.box("ck", 515, 410, 455, 60, "Megabytes and seconds to start, packed densely.\nWeaker isolation: all containers share one kernel.", **OKBOX)
    d.write(OUT)
