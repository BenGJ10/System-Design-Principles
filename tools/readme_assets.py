"""Build the SVG graphics used by the root README (banner, roadmap, interview framework).

Usage:  python3 tools/readme_assets.py
Edit CHAPTERS below (e.g. change a status to "done") and re-run to refresh assets/roadmap.svg.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"

STATUS = {
    "done": ("#10B981", "REVAMPED"),
    "notes": ("#F59E0B", "NOTES"),
    "planned": ("#94A3B8", "PLANNED"),
}

CHAPTERS = [
    ("Foundations", "Scalability · Availability · CAP", "Consistency · Estimation", "done"),
    ("Networking", "TCP/UDP · HTTP · TLS · DNS", "CDN · APIs · Real-time", "done"),
    ("Load Balancing", "L4 vs L7 · Algorithms", "Health checks · Failover", "notes"),
    ("Databases", "SQL vs NoSQL · Indexing", "Replication · Sharding", "notes"),
    ("Caching", "Cache-aside · Write policies", "Eviction · Invalidation", "notes"),
    ("Messaging", "Queues · Pub/Sub · Kafka", "Event-driven design", "notes"),
    ("Distributed Systems", "Consensus · Quorums", "Clocks · 2PC & Sagas", "planned"),
    ("Reliability Patterns", "Rate limiting · Breakers", "Disaster recovery", "planned"),
    ("Architecture Patterns", "CQRS · Event sourcing", "Service mesh · Serverless", "planned"),
    ("Observability", "Logs · Metrics · Traces", "SLOs · Safe deploys", "planned"),
    ("Security", "AuthN/Z · OAuth · JWT", "TLS · API security", "planned"),
    ("Case Studies", "URL shortener · Chat", "Feed · YouTube · Uber", "notes"),
]


def t(x, y, s, size=14, fill="#0F172A", weight=400, anchor="start", opacity=1, ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" opacity="{opacity}" letter-spacing="{ls}">{escape(s)}</text>')


def banner():
    W, H = 1200, 300
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
         '<stop offset="0" stop-color="#0B1220"/><stop offset="0.55" stop-color="#172554"/>'
         '<stop offset="1" stop-color="#1E3A8A"/></linearGradient>'
         '<linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22D3EE"/>'
         '<stop offset="1" stop-color="#818CF8"/></linearGradient>'
         '<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">'
         '<path d="M28 0H0V28" fill="none" stroke="#FFFFFF" stroke-opacity="0.05"/></pattern></defs>',
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>',
         t(64, 92, "OPEN-SOURCE STUDY GUIDE", 15, "#67E8F9", 600, ls=3),
         t(64, 152, "System Design Principles", 52, "#FFFFFF", 700),
         f'<rect x="64" y="172" width="120" height="5" rx="2.5" fill="url(#acc)"/>',
         t(64, 214, "From first principles to real-world architectures.", 21, "#CBD5E1"),
         ]
    # tag chips
    x = 64
    for tag in ["High-Level Design", "Low-Level Design", "Interview prep", "Diagrams"]:
        w = len(tag) * 8.2 + 28
        p.append(f'<rect x="{x}" y="238" width="{w:.0f}" height="30" rx="15" fill="#FFFFFF" fill-opacity="0.08" stroke="#FFFFFF" stroke-opacity="0.18"/>')
        p.append(t(x + w / 2, 258, tag, 14, "#E2E8F0", 500, "middle"))
        x += w + 10

    # decorative architecture sketch on the right
    def box(cx, cy, w, h, label, color):
        return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="9" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-width="1.6"/>'
                + t(cx, cy + 5, label, 13, "#E2E8F0", 600, "middle"))

    def line(x1, y1, x2, y2, dash=False):
        d = ' stroke-dasharray="5 5"' if dash else ""
        return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#93C5FD" stroke-opacity="0.65" stroke-width="1.6"{d}/>'

    cx0 = 800
    p += [line(cx0, 150, cx0 + 70, 150), line(cx0 + 150, 150, cx0 + 205, 85), line(cx0 + 150, 150, cx0 + 205, 150),
          line(cx0 + 150, 150, cx0 + 205, 215), line(cx0 + 275, 85, cx0 + 320, 130), line(cx0 + 275, 150, cx0 + 320, 150),
          line(cx0 + 275, 215, cx0 + 320, 170), line(cx0 + 240, 108, cx0 + 240, 127, True)]
    p.append(f'<circle cx="{cx0 - 18}" cy="150" r="20" fill="#22D3EE" fill-opacity="0.18" stroke="#22D3EE" stroke-width="1.6"/>')
    ux = cx0 - 18
    p.append(f'<circle cx="{ux}" cy="144" r="5" fill="#E2E8F0"/>')
    p.append(f'<path d="M{ux - 9} 161 a9 8 0 0 1 18 0 z" fill="#E2E8F0"/>')
    p.append(box(cx0 + 110, 150, 80, 40, "LB", "#A78BFA"))
    for y, lab in [(85, "app"), (150, "app"), (215, "app")]:
        p.append(box(cx0 + 240, y, 70, 38, lab, "#F59E0B"))
    # database cylinder
    dx, dy = cx0 + 355, 150
    p.append(f'<path d="M{dx - 32} {dy - 26} v52 a32 10 0 0 0 64 0 v-52" fill="#34D399" fill-opacity="0.16" stroke="#34D399" stroke-width="1.6"/>')
    p.append(f'<ellipse cx="{dx}" cy="{dy - 26}" rx="32" ry="10" fill="#0F2A3F" stroke="#34D399" stroke-width="1.6"/>')
    p.append(t(dx, dy + 12, "DB", 13, "#E2E8F0", 600, "middle"))
    p.append(t(cx0 + 160, 272, "client → load balancer → stateless apps → data", 13, "#94A3B8", 400, "middle"))
    p.append("</svg>")
    return "\n".join(p)


def roadmap():
    W, cols, cw, ch, gx, gy = 1200, 4, 258, 132, 36, 58
    x0, y0 = (W - (cols * cw + (cols - 1) * gx)) / 2, 84
    rows = (len(CHAPTERS) + cols - 1) // cols
    H = y0 + rows * ch + (rows - 1) * gy + 40
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" rx="18" fill="#F8FAFC" stroke="#E2E8F0"/>',
         t(x0, 46, "Learning path", 24, "#0F172A", 700)]
    # legend
    lx = W - x0
    for key in ["planned", "notes", "done"]:
        color, label = STATUS[key]
        w = len(label) * 8 + 30
        lx -= w
        p.append(f'<circle cx="{lx + 8}" cy="40" r="6" fill="{color}"/>')
        p.append(t(lx + 20, 45, label.title(), 13, "#475569", 600))
        lx -= 14

    pos = []
    for i in range(len(CHAPTERS)):
        r, c = divmod(i, cols)
        if r % 2 == 1:
            c = cols - 1 - c  # snake
        pos.append((x0 + c * (cw + gx), y0 + r * (ch + gy)))
    # connectors (drawn first)
    for i in range(len(pos) - 1):
        (ax, ay), (bx, by) = pos[i], pos[i + 1]
        if ay == by:
            y = ay + ch / 2
            x1, x2 = (ax + cw, bx) if bx > ax else (ax, bx + cw)
            p.append(f'<path d="M{x1} {y} L{x2} {y}" stroke="#CBD5E1" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
        else:
            x = ax + cw / 2
            p.append(f'<path d="M{x} {ay + ch} L{x} {by}" stroke="#CBD5E1" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    for i, ((title, l1, l2, st), (x, y)) in enumerate(zip(CHAPTERS, pos)):
        color, label = STATUS[st]
        p.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>')
        p.append(f'<rect x="{x}" y="{y}" width="6" height="{ch}" rx="3" fill="{color}"/>')
        p.append(f'<circle cx="{x + 34}" cy="{y + 34}" r="17" fill="{color}" fill-opacity="0.15"/>')
        p.append(t(x + 34, y + 40, str(i + 1), 16, color if st != "planned" else "#64748B", 700, "middle"))
        p.append(t(x + 60, y + 40, title, 17, "#0F172A", 700))
        p.append(t(x + 22, y + 74, l1, 13, "#475569"))
        p.append(t(x + 22, y + 93, l2, 13, "#475569"))
        pw = len(label) * 7.4 + 18
        p.append(f'<rect x="{x + 22}" y="{y + ch - 30}" width="{pw:.0f}" height="20" rx="10" fill="{color}" fill-opacity="0.14"/>')
        p.append(t(x + 22 + pw / 2, y + ch - 16, label, 11, "#334155" if st == "planned" else color, 700, "middle", ls=0.6))
    p.append("</svg>")
    return "\n".join(p)


def framework():
    steps = [("Clarify", "requirements", "~5 min"), ("Estimate", "scale", "~5 min"), ("Define", "API & data model", "~5 min"),
             ("Draw", "high-level design", "~10 min"), ("Deep-dive", "bottlenecks & failures", "~15 min"), ("Wrap up", "trade-offs", "~5 min")]
    colors = ["#4F46E5", "#4361EE", "#3B76EF", "#2D8BE8", "#1AA0DB", "#06B6D4"]
    W, H, pad = 1200, 150, 24
    sw = (W - 2 * pad) / len(steps)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" rx="18" fill="#F8FAFC" stroke="#E2E8F0"/>']
    for i, ((a, b, tm), c) in enumerate(zip(steps, colors)):
        x, y, h, tip = pad + i * sw, 30, 90, 20
        left_notch = f"L{x + tip} {y + h / 2} " if i else ""
        d = (f"M{x} {y} L{x + sw - tip} {y} L{x + sw} {y + h / 2} L{x + sw - tip} {y + h} L{x} {y + h} {left_notch}Z")
        p.append(f'<path d="{d}" fill="{c}" stroke="#F8FAFC" stroke-width="3"/>')
        cx = x + sw / 2 + (6 if i else -4)
        p.append(t(cx, y + 28, f"STEP {i + 1}", 11, "#E0E7FF", 700, "middle", ls=1.5))
        p.append(t(cx, y + 52, a, 19, "#FFFFFF", 700, "middle"))
        p.append(t(cx, y + 72, b, 13, "#E0F2FE", 500, "middle"))
        p.append(t(cx, y + h + 22, tm, 12, "#64748B", 600, "middle"))
    p.append("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "roadmap.svg").write_text(roadmap())
    (OUT / "framework.svg").write_text(framework())
    print("wrote", *(f.name for f in sorted(OUT.glob("*.svg"))))
