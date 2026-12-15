"""Diagrams for Security/ (chapter 11)."""
from gen import Diagram

CHAPTER_DIR = "Security"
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
PURPBOX = dict(fill="#F5F3FF", stroke="#C4B5FD", color="#4C1D95", header=True, align="left", size=12)
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=12)


def c(st):
    return dict(st, align="center")


def build(OUT):
    # ---------------------------------------------------------------- lesson 1
    d = Diagram("defense-in-depth", "Defence in depth: many layers, each assuming the others can fail", 1000, 500,
                "An attacker must get past every layer to reach the data. One mistake in one layer shouldn't be enough.")
    layers = [("Edge", "DDoS protection, WAF, TLS, rate limits", "#FEE2E2", "#FCA5A5"),
              ("Network", "private subnets, security groups, mTLS between services", "#FFEDD5", "#FDBA74"),
              ("Identity", "authentication, MFA, short-lived tokens", "#FEF9C3", "#FDE047"),
              ("Application", "authorisation checks, input validation, safe queries", "#DCFCE7", "#86EFAC"),
              ("Data", "encryption at rest, least-privilege DB users, backups", "#DBEAFE", "#93C5FD")]
    for i, (name, body, fill, stroke) in enumerate(layers):
        x, y = 30 + i * 40, 75 + i * 45
        w, h = 620 - i * 80, 400 - i * 70
        d.box(f"l{i}", x, y, w, h, "", fill=fill, stroke=stroke)
        d.note(x + 14, y + 22, name, size=13, color="#0F172A", weight="bold")
        d.note(x + 14, y + 40, body, size=11, color="#334155")
    d.node("db", "db", 320, 305, "customer data", size=40)
    d.node("att", "attacker", 720, 95, "attacker", size=48)
    d.box("k1", 690, 190, 280, 130, "Also around every layer\n• monitoring and audit logs\n  (notice the attack)\n• patching and secure builds\n• people and process:\n  training, reviews, incident plans", **INFO)
    d.box("k2", 690, 340, 280, 115, "Example: a SQL injection bug\nslips past code review. The\nWAF blocks the common payloads,\nthe DB user can't read other\ntables, and the alert fires.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 2
    d = Diagram("session-vs-token", "Staying logged in: server sessions vs self-contained tokens", 1000, 480,
                "After Ben logs in, every later request must prove who he is. Two common ways to do it.")
    d.group("a", "panel", 30, 75, 455, 280, "Server-side session (cookie)")
    d.node("ab", "browser", 55, 150, "Ben's browser", size=44)
    d.node("as", "server", 220, 150, "app server", size=44)
    d.node("ar", "cache", 390, 150, "session store\n(Redis)", size=44)
    d.edge("ab", "as", "Cookie: sid=8f2a…", color=BLUE)
    d.edge("as", "ar", "look up sid", color=BLUE)
    d.box("ac", 50, 255, 415, 80, "sid=8f2a → {user: ben, roles: [customer],\n           expires: 18:30}\nThe cookie is just a random ID; the data stays on the server.", **dict(CODE, size=11))
    d.group("b", "panel", 515, 75, 455, 280, "Self-contained token (e.g. JWT)")
    d.node("bb", "mobile", 540, 150, "Ben's app", size=44)
    d.node("bs", "server", 760, 150, "any app server", size=44)
    d.edge("bb", "bs", "Authorization: Bearer eyJ…", color=PURPLE)
    d.box("bc", 535, 255, 415, 80, "{sub: ben, roles: [customer], exp: 18:30}\n+ signature\nThe server checks the signature; no lookup needed.", **dict(CODE, size=11))
    d.box("k1", 30, 375, 455, 85, "Easy to log out or revoke (delete the session).\nNeeds a shared store every request.\nBest for browser web apps.", **c(OKBOX))
    d.box("k2", 515, 375, 455, 85, "No shared lookup; works across services and APIs.\nHard to revoke before it expires, so keep it short-lived.\nBest for APIs, mobile and service-to-service.", **c(BLUEBOX))
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 3
    d = Diagram("jwt-structure", "Inside a JSON Web Token", 1000, 470,
                "Three base64url parts joined by dots. Anyone can read the first two; only the issuer can produce a valid third.")
    d.box("tok", 30, 80, 940, 44, "eyJhbGciOiJSUzI1NiIsImtpZCI6ImsxIn0 . eyJzdWIiOiJiZW4iLCJyb2xlIjoiY3VzdG9tZXIiLCJleHAiOjE3NzI2MTk… . SflKxwRJSMeKKF2QT4fwpMeJf36P…", **dict(CODE, size=11, align="center"))
    parts = [("h", 30, "Header", '{\n  "alg": "RS256",\n  "kid": "k1",\n  "typ": "JWT"\n}', BADBOX, "which algorithm and key\nsigned it"),
             ("p", 355, "Payload (claims)", '{\n  "iss": "https://auth.shop.in",\n  "sub": "ben",\n  "aud": "orders-api",\n  "exp": 1772619000,\n  "role": "customer"\n}', PURPBOX, "who, for which API,\nuntil when. NOT encrypted"),
             ("s", 680, "Signature", "RSASHA256(\n  base64url(header) + \".\" +\n  base64url(payload),\n  issuer's PRIVATE key\n)", BLUEBOX, "proves it wasn't changed\nand who issued it")]
    for k, x, title, body, st, note in parts:
        d.box(k, x, 145, 290, 160, f"{title}\n{body}", **dict(st, mono=True, size=11))
        d.note(x + 145, 325, note.split("\n")[0], size=11, anchor="middle", color=GREY)
        d.note(x + 145, 341, note.split("\n")[1], size=11, anchor="middle", color=GREY)
    d.box("v", 30, 365, 940, 85, "An API verifies every token: check the signature with the issuer's PUBLIC key (from its JWKS URL, cached), then check\nalg is one you expect (never \"none\"), iss is your issuer, aud is this API, exp is in the future. Only then trust sub and role.\nNever put secrets or personal data in the payload: it's only encoded, and anyone holding the token can read it.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 4
    d = Diagram("oauth-roles", "OAuth 2.0: letting an app act for you without your password", 1000, 480,
                "Anna lets a photo-printing app read her photos. She signs in at the photo service, never at the printing app.")
    d.node("ro", "user", 60, 120, "Anna\n(resource owner)")
    d.node("cl", "website", 330, 120, "PrintNow app\n(client)")
    d.node("as", "idp", 640, 120, "Authorization server\n(login + consent)")
    d.node("rs", "server", 640, 300, "Photos API\n(resource server)")
    d.edge("ro", "cl", "1. \"Print my photos\"", color=GREY)
    d.edge("cl", "as", "2. redirect Anna to log in", color=BLUE, points=[(358, 95), (668, 95)])
    d.edge("ro", "as", "3. Anna logs in, approves photos.read", color=GOOD, points=[(88, 245), (740, 245), (740, 148)])
    d.edge("as", "cl", "4. code → 5. access token", color=PURPLE)
    d.edge("cl", "rs", "6. GET /photos + token", color=HOT, points=[(358, 328)])
    d.box("k1", 790, 270, 180, 130, "The token is limited:\nscope photos.read only,\nexpires in 1 hour,\nAnna can revoke it.\nPrintNow never sees\nher password.", **OKBOX)
    d.box("k2", 30, 410, 940, 50, "OAuth 2.0 is about authorisation (what an app may do). OpenID Connect adds an ID token on top, so the app also learns who Anna is: that's \"Sign in with Google\".", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 5
    d = Diagram("rbac-abac", "Two ways to decide \"may this user do this?\"", 1000, 480,
                "RBAC grants permissions through roles. ABAC evaluates rules over attributes of the user, the resource and the request.")
    d.group("r", "panel", 30, 75, 455, 290, "RBAC: role-based")
    users = ["Ben", "Anna", "Wilson"]
    roles = [("viewer", 140), ("editor", 215), ("admin", 290)]
    perms = [("invoice:read", 120), ("invoice:write", 180), ("invoice:delete", 240), ("users:manage", 300)]
    for i, u in enumerate(users):
        d.box(f"u{i}", 50, 120 + i * 80, 90, 36, u, **c(BLUEBOX))
    for k, (r, y) in enumerate(roles):
        d.box(f"r{k}", 195, y - 18, 100, 36, r, **c(PURPBOX))
    for k, (p, y) in enumerate(perms):
        d.box(f"p{k}", 345, y - 15, 125, 30, p, **dict(c(OKBOX), size=11))
    for a, b in [("u0", "r0"), ("u1", "r1"), ("u2", "r2")]:
        d.edge(a, b, color=GREY)
    for a, b in [("r0", "p0"), ("r1", "p0"), ("r1", "p1"), ("r2", "p2"), ("r2", "p3")]:
        d.edge(a, b, color=GREY)
    d.group("a", "panel", 515, 75, 455, 290, "ABAC: attribute-based")
    d.box("req", 535, 110, 180, 110, "Request\nuser: Anna\n  dept=finance, region=IN\naction: approve\nresource: invoice 77\n  amount=₹4,20,000", **dict(INFO, size=11))
    d.node("pdp", "usershield", 770, 125, "policy engine\n(OPA, Cedar)", size=48)
    d.box("pol", 535, 240, 415, 105, "allow approve if\n  user.dept == \"finance\" and\n  user.region == resource.region and\n  resource.amount <= 5,00,000 and\n  time is within business hours", **dict(CODE, size=11))
    d.box("dec", 870, 120, 85, 60, "ALLOW", **c(OKBOX))
    d.edge("req", "pdp", color=BLUE)
    d.edge("pdp", "dec", color=GOOD)
    d.box("k1", 30, 385, 455, 75, "Simple to understand and audit. Struggles with fine rules\n(\"only their own region\") and leads to role explosion.", **WARN)
    d.box("k2", 515, 385, 455, 75, "Expressive and fine-grained. Harder to audit\n(\"who can see this?\"). Many systems use RBAC + a few rules.", **BLUEBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 6
    d = Diagram("envelope-encryption", "Envelope encryption with a key management service", 1000, 480,
                "Data is encrypted with a data key. The data key is itself encrypted by a master key that never leaves the KMS.")
    d.node("kms", "kms", 60, 110, "KMS / HSM\nmaster key (KEK)\nnever leaves")
    d.node("app", "app", 330, 110, "Orders service")
    d.box("dk", 520, 85, 190, 70, "data key (DEK)\nplaintext: used in memory,\nthen thrown away", **c(WARN))
    d.box("edk", 520, 175, 190, 55, "data key, encrypted\nby the master key", **c(PURPBOX))
    d.node("db", "db", 820, 120, "stored together:\nciphertext +\nencrypted data key")
    d.edge("app", "kms", "1. GenerateDataKey", color=BLUE)
    d.edge("app", "dk", "2. encrypt data (AES-256-GCM)", color=HOT, points=[(358, 70), (615, 70)])
    d.edge("edk", "db", "3. store", color=GOOD)
    d.box("why", 30, 265, 455, 190, "Why the envelope?\n• The master key is in hardware with audit logs and\n  access policies; apps never hold it.\n• Encrypting gigabytes locally is fast; only the small\n  data key goes to the KMS.\n• Rotating the master key re-wraps data keys, not data.\n• Revoke the service's KMS permission and the\n  data becomes unreadable to it.", **INFO)
    d.box("rd", 515, 265, 455, 190, "Reading it back\n1. Load the ciphertext and the encrypted data key.\n2. Ask the KMS to decrypt the data key (checked\n   against IAM policy, logged).\n3. Decrypt the data in memory; discard the key.\n\nAWS KMS, Google Cloud KMS, Azure Key Vault and\nHashiCorp Vault Transit all work this way.", **OKBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 7
    d = Diagram("password-hashing", "Storing passwords: salt and a slow hash", 1000, 470,
                "Never store a password or a fast hash of it. Store a slow, salted hash that is expensive to guess.")
    d.group("s", "panel", 30, 75, 455, 250, "Sign-up")
    d.box("pw", 50, 115, 150, 44, "password\n\"mango42!\"", **c(BADBOX))
    d.box("salt", 50, 180, 150, 44, "random salt\n16 bytes, per user", **c(BLUEBOX))
    d.node("argon", "hash", 250, 140, "Argon2id\n(64 MB, 3 passes)", size=48)
    d.box("st", 50, 255, 415, 50, "$argon2id$v=19$m=65536,t=3,p=1$c2FsdA$Kx9…", **dict(CODE, size=11))
    d.edge("pw", "argon", color=GREY)
    d.edge("salt", "argon", color=GREY)
    d.edge("argon", "st", "store this string", color=GOOD, points=[(274, 230)])
    d.group("l", "panel", 515, 75, 455, 250, "Login")
    d.box("lp", 535, 115, 150, 44, "typed password", **c(BADBOX))
    d.box("ls", 535, 180, 150, 44, "salt + settings\nfrom stored string", **c(BLUEBOX))
    d.node("la", "hash", 730, 140, "Argon2id", size=48)
    d.box("cmp", 820, 135, 135, 60, "compare in\nconstant time", **c(OKBOX))
    d.edge("lp", "la", color=GREY)
    d.edge("ls", "la", color=GREY)
    d.edge("la", "cmp", color=GOOD)
    d.box("k1", 30, 345, 300, 105, "Salt: identical passwords get\ndifferent hashes, so precomputed\ntables and \"crack once, match\nmany\" don't work.", **INFO)
    d.box("k2", 350, 345, 300, 105, "Slow on purpose: ~100 ms per\nguess for you at login, but billions\nof guesses become years for an\nattacker with a stolen database.", **OKBOX)
    d.box("k3", 670, 345, 300, 105, "Never: plain text, encryption,\nMD5, SHA-1 or a single SHA-256.\nGPUs try billions of those\nper second.", **BADBOX)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 8
    d = Diagram("hmac-signing", "Signing requests with HMAC: proving who sent it and that it wasn't changed", 1000, 470,
                "A payment provider sends Wilson's shop a webhook. Both sides share a secret; only they can produce the signature.")
    d.node("pp", "payment", 50, 120, "Payment provider")
    d.box("sig1", 200, 85, 280, 100, "sig = HMAC-SHA256(secret,\n  timestamp + \".\" + body)\nsend headers:\n  X-Timestamp: 1772619000\n  X-Signature: 5f1c…", **dict(CODE, size=11))
    d.node("shop", "server", 560, 120, "Wilson's shop\n/webhooks/payments")
    d.box("chk", 700, 85, 270, 130, "1. timestamp within 5 minutes?\n   (blocks replays)\n2. recompute HMAC with the\n   shared secret\n3. constant-time compare\n4. dedupe by event ID", **dict(CODE, size=11))
    d.edge("pp", "shop", "POST {event: payment.captured, order: 9142}", color=BLUE, points=[(78, 230), (588, 230)])
    d.node("att", "attacker", 300, 270, "attacker changes\namount or replays", size=44)
    d.edge("att", "shop", "rejected: signature mismatch / too old", color=BAD, dashed=True, points=[(588, 298)])
    d.box("k", 30, 375, 940, 70, "The same idea signs API requests (AWS Signature V4 signs method, path, headers, body and time with your secret key).\nHMAC proves integrity and origin to someone who shares the key. Public-key signatures (like JWT RS256) let anyone verify without the secret.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 9
    d = Diagram("csrf-attack", "Cross-site request forgery (CSRF)", 1000, 450,
                "Ben is logged in to his bank. A page on another site silently makes his browser send a request to the bank, with his cookie.")
    d.node("ben", "browser", 60, 150, "Ben's browser\n(logged in to bank.in)")
    d.node("evil", "attacker", 330, 60, "evil.example\n(page Ben visits)", size=48)
    d.node("bank", "server", 640, 150, "bank.in")
    d.edge("evil", "ben", "hidden form auto-submits", color=BAD, dashed=True)
    d.edge("ben", "bank", "POST /transfer to=attacker amount=50000\nCookie: session=… (sent automatically)", color=BAD)
    d.box("fix", 760, 75, 210, 230, "Defences\n• SameSite=Lax or Strict\n  cookies (browser won't\n  send them cross-site)\n• CSRF token in every\n  form, checked by server\n• check Origin header\n• re-confirm risky actions\n  (OTP, password)", **OKBOX)
    d.box("k", 30, 340, 700, 85, "The bank sees a valid session cookie and can't tell Ben didn't mean it. CSRF abuses the browser's habit of\nattaching cookies automatically. APIs that use an Authorization header instead of cookies aren't affected,\nbecause other sites can't make the browser add that header.", **WARN)
    d.write(OUT)

    d = Diagram("ssrf-attack", "Server-side request forgery (SSRF)", 1000, 460,
                "A \"fetch preview from URL\" feature is tricked into calling internal addresses the attacker can't reach directly.")
    d.node("att", "attacker", 50, 140, "attacker")
    d.group("vpc", "secure", 220, 70, 520, 280, "Inside the cloud network")
    d.node("app", "server", 260, 140, "link-preview\nservice")
    d.node("md", "cloud", 520, 95, "cloud metadata\n169.254.169.254\n(IAM credentials!)", size=48)
    d.node("adm", "server", 520, 240, "internal admin API\n10.0.3.8:8080", size=48)
    d.edge("att", "app", "url=http://169.254.169.254/…", color=BAD)
    d.edge("app", "md", color=BAD, dashed=True)
    d.edge("app", "adm", color=BAD, dashed=True)
    d.box("fix", 770, 75, 200, 275, "Defences\n• allow-list of schemes\n  and domains\n• resolve DNS, then block\n  private, loopback and\n  link-local IPs (and on\n  every redirect)\n• fetch via an egress\n  proxy with no internal\n  access\n• IMDSv2 (session token\n  required) on AWS", **OKBOX)
    d.box("k", 30, 370, 940, 65, "The server is inside the trusted network, so it can reach things the attacker can't. The 2019 Capital One breach used SSRF to read\ncloud credentials from the metadata service and then download data from storage buckets.", **WARN)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 10
    d = Diagram("vpc-security", "Network layout for a secure web application", 1000, 540,
                "Only the load balancer is reachable from the internet. Each tier accepts traffic only from the tier in front of it.")
    d.node("users", "users", 40, 230, "users")
    d.node("att", "attacker", 40, 380, "botnet", size=44)
    d.node("edge", "edge", 175, 230, "CDN + WAF +\nDDoS protection")
    d.edge("users", "edge", color=GREY)
    d.edge("att", "edge", "flood / bad payloads blocked", color=BAD, dashed=True)
    d.group("vpc", "region", 300, 70, 670, 400, "VPC 10.0.0.0/16")
    d.group("pub", "net", 320, 105, 190, 340, "Public subnet")
    d.node("alb", "lb", 385, 175, "load balancer\nSG: 443 from\nanywhere", size=48)
    d.node("nat", "router", 385, 330, "NAT gateway\n(outbound only:\nupdates, APIs)", size=44)
    d.group("prv", "az", 530, 105, 200, 340, "Private subnet")
    d.node("app", "server", 600, 175, "app servers\nSG: 8080 only\nfrom LB's SG", size=48)
    d.node("bas", "usershield", 600, 330, "admin access via\nSSO + session\nmanager, no SSH", size=44)
    d.group("iso", "secure", 750, 105, 200, 340, "Isolated subnet")
    d.node("db", "db", 820, 175, "database\nSG: 5432 only\nfrom app's SG", size=48)
    d.node("kms", "kms", 820, 330, "KMS, storage via\nprivate endpoints", size=44)
    d.edge("edge", "alb", color=GOOD)
    d.edge("alb", "app", color=GOOD)
    d.edge("app", "db", color=GOOD)
    d.edge("app", "nat", color=GREY, dashed=True)
    d.box("k", 30, 485, 940, 40, "Security groups: stateful allow-rules per instance. NACLs: stateless rules per subnet, a second coarse layer. Neither replaces authentication.", **INFO)
    d.write(OUT)

    # ---------------------------------------------------------------- lesson 11
    d = Diagram("pci-tokenization", "Shrinking compliance scope with tokenisation", 1000, 470,
                "Card numbers go straight from the browser to the payment provider. Wilson's servers only ever see a token.")
    d.node("b", "browser", 50, 150, "checkout page\n(provider's hosted\ncard field / iframe)")
    d.node("pp", "payment", 330, 70, "payment provider\n(PCI DSS Level 1)\nstores the card")
    d.group("scope", "plain", 480, 130, 490, 200, "Wilson's systems: card data never enters")
    d.node("app", "server", 560, 190, "checkout\nservice")
    d.node("db", "db", 760, 190, "orders DB\ntok_8Hc2…, last4 4242")
    d.edge("b", "pp", "card number (direct)", color=HOT)
    d.edge("pp", "b", "token tok_8Hc2…", color=GOOD, points=[(358, 180)])
    d.edge("b", "app", "token only", color=GOOD, points=[(200, 218)])
    d.edge("app", "pp", "charge tok_8Hc2… ₹1,250", color=BLUE, points=[(588, 98)])
    d.edge("app", "db", color=GREY)
    d.box("k1", 30, 350, 455, 95, "Without tokenisation every server, log and backup that\ntouches card numbers is in PCI scope: hundreds of\ncontrols and a yearly audit for all of them.", **WARN)
    d.box("k2", 515, 350, 455, 95, "With it, Wilson's shop usually qualifies for the short\nself-assessment (SAQ A). The same idea applies to\nAadhaar, PAN and other sensitive identifiers.", **OKBOX)
    d.write(OUT)
