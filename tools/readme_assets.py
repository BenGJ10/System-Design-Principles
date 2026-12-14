"""Build the animated SVG graphics used by the root README.

    python3 tools/readme_assets.py        (needs `cd tools && npm install` once, for the icons)

Outputs assets/banner.svg, assets/roadmap.svg and assets/framework.svg.
The animations use plain CSS keyframes and SMIL, which GitHub renders inside <img> tags.
Everything also has a sensible static state (for viewers without animation, and for
prefers-reduced-motion).
"""
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICONS = Path(__file__).resolve().parent / "node_modules" / "@tabler" / "icons" / "icons" / "outline"

STYLE = """<style>
text{font-family:Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
.flow{stroke-dasharray:6 7;animation:dash 1.2s linear infinite}
.flow-slow{stroke-dasharray:3 9;animation:dash 2.4s linear infinite}
@keyframes dash{to{stroke-dashoffset:-13}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.6s ease-out infinite}
@keyframes pulse{0%{transform:scale(1);opacity:.55}80%,100%{transform:scale(1.8);opacity:0}}
.fade{animation:fadeUp .8s cubic-bezier(.2,.7,.2,1) both}
@keyframes fadeUp{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.drift{animation:drift 14s ease-in-out infinite alternate}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(-40px,18px)}}
.drift2{animation:drift2 16s ease-in-out infinite alternate}
@keyframes drift2{from{transform:translate(0,0)}to{transform:translate(36px,-14px)}}
.sweep{animation:sweep 5.5s ease-in-out infinite}
@keyframes sweep{0%{transform:translateX(-160px)}60%,100%{transform:translateX(760px)}}
%EXTRA%
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

DEFS = """<defs>
<filter id="sh" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="1.5" stdDeviation="2.2" flood-color="#0F172A" flood-opacity=".08"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3"/></filter>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="#E2E8F0"/></pattern>
<radialGradient id="blobA"><stop offset="0" stop-color="#DBEAFE" stop-opacity=".95"/><stop offset="1" stop-color="#DBEAFE" stop-opacity="0"/></radialGradient>
<radialGradient id="blobB"><stop offset="0" stop-color="#EDE9FE" stop-opacity=".9"/><stop offset="1" stop-color="#EDE9FE" stop-opacity="0"/></radialGradient>
<radialGradient id="blobC"><stop offset="0" stop-color="#DCFCE7" stop-opacity=".85"/><stop offset="1" stop-color="#DCFCE7" stop-opacity="0"/></radialGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#0891B2"/></linearGradient>
%EXTRA%
</defs>"""


def svg_open(w, h, title, desc, extra_style="", extra_defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>\n'
            + STYLE.replace("%EXTRA%", extra_style) + "\n" + DEFS.replace("%EXTRA%", extra_defs) + "\n"
            + f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>'
            + f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="url(#dots)" opacity=".55"/>')


def watermark(w, h):
    return (f'<text x="{w - 22}" y="{h - 12}" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" '
            f'fill="#94A3B8" text-anchor="end" letter-spacing="0.6">bengj</text>')


def T(x, y, s, size=14, fill="#0F172A", weight=500, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def glyph(name, x, y, size, color="#FFFFFF", sw=1.8):
    """Tabler outline icon (24×24) drawn at (x, y) with the given size."""
    raw = (ICONS / f"{name}.svg").read_text()
    inner = re.sub(r"^.*?<svg[^>]*>", "", raw, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner).strip()
    k = size / 24
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def chip(x, y, label, color, bg, border, size=12):
    w = len(label) * size * 0.58 + 30
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="28" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.2"/>'
            f'<circle cx="{x + 13:.1f}" cy="{y + 14:.1f}" r="3.5" fill="{color}"/>'
            + T(x + 22, y + 18.5, label, size, color, 650)), w


# --------------------------------------------------------------------------------------- banner
def banner():
    W, H = 1200, 340
    p = [svg_open(W, H, "System Design Principles",
                  "A study guide from first principles to real-world architectures: high-level design, low-level design and interview prep.",
                  extra_defs='<clipPath id="wm"><rect x="56" y="96" width="640" height="70"/></clipPath>')]
    p.append('<g class="drift"><circle cx="1000" cy="80" r="240" fill="url(#blobA)"/></g>')
    p.append('<g class="drift2"><circle cx="760" cy="310" r="170" fill="url(#blobB)"/></g>')
    p.append('<g class="drift"><circle cx="1150" cy="320" r="130" fill="url(#blobC)"/></g>')

    # left: logo, title, subtitle, chips
    p.append('<g class="fade">')
    p.append('<rect x="56" y="106" width="60" height="60" rx="15" fill="url(#brand)"/>')
    p.append(glyph("topology-star-3", 68, 118, 36))
    p.append('<text x="132" y="151" font-size="44" font-weight="800" fill="#0F172A" letter-spacing="-1">System Design '
             '<tspan fill="#4F46E5">Principles</tspan></text>')
    p.append('<g clip-path="url(#wm)"><rect class="sweep" x="0" y="96" width="110" height="70" fill="url(#shine)"/></g>')
    p.append(T(58, 200, "From first principles to real-world architectures", 21, "#334155", 600))
    p.append(T(58, 228, "A structured study guide for high-level design, low-level design and system design interviews.",
               13.5, "#64748B", 500))
    x = 58
    for label, c, bg, bd in (("Foundations", "#4F46E5", "#EEF2FF", "#C7D2FE"), ("Networking", "#0284C7", "#F0F9FF", "#BAE6FD"),
                             ("Databases", "#C026D3", "#FDF4FF", "#F5D0FE"), ("Caching", "#DC2626", "#FEF2F2", "#FECACA"),
                             ("Messaging", "#DB2777", "#FDF2F8", "#FBCFE8"), ("Case studies", "#16A34A", "#F0FDF4", "#BBF7D0")):
        svg, w = chip(x, 252, label, c, bg, bd)
        p.append(svg)
        x += w + 8
    p.append('</g>')

    # right: a tiny live architecture with packets flowing through it
    nodes = {
        "users": (745, 170, "Users", "users", "#475569"),
        "lb": (860, 170, "Load balancer", "arrows-split-2", "#7C3AED"),
        "s1": (985, 95, "Service", "server", "#EA580C"),
        "s2": (985, 170, "Service", "server", "#EA580C"),
        "s3": (985, 245, "Service", "server", "#EA580C"),
        "cache": (1110, 110, "Cache", "bolt", "#DC2626"),
        "db": (1110, 230, "Database", "database", "#C026D3"),
    }
    links = [("users", "lb"), ("lb", "s1"), ("lb", "s2"), ("lb", "s3"), ("s1", "cache"), ("s2", "cache"),
             ("s2", "db"), ("s3", "db")]
    p.append('<g class="fade" style="animation-delay:.25s">')
    for a, b in links:
        (x1, y1), (x2, y2) = nodes[a][:2], nodes[b][:2]
        p.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#CBD5E1" stroke-width="1.6" fill="none"/>')
        p.append(f'<path class="flow-slow" d="M{x1} {y1} L{x2} {y2}" stroke="#94A3B8" stroke-width="1.6" fill="none"/>')
    p.append('<circle class="pulse" cx="860" cy="170" r="24" fill="none" stroke="#7C3AED" stroke-width="2"/>')
    for key, (cx, cy, label, icon, color) in nodes.items():
        r = 22
        p.append(f'<g filter="url(#sh)"><rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="11" fill="{color}"/></g>')
        p.append(glyph(icon, cx - 12, cy - 12, 24))
        p.append(T(cx, cy + r + 15, label, 11, "#475569", 600, "middle"))
    routes = [("users", "lb", "s1", "cache"), ("users", "lb", "s2", "db"), ("users", "lb", "s3", "db"),
              ("users", "lb", "s2", "cache")]
    colors = ["#4F46E5", "#0891B2", "#16A34A", "#DB2777"]
    for i, (route, col) in enumerate(zip(routes, colors)):
        pts = [nodes[k][:2] for k in route]
        path = "M" + " L".join(f"{x} {y}" for x, y in pts)
        p.append(f'<circle r="4.5" fill="{col}" opacity="0"><animateMotion dur="3.2s" begin="{i * 0.8}s" repeatCount="indefinite" '
                 f'path="{path}"/><animate attributeName="opacity" dur="3.2s" begin="{i * 0.8}s" repeatCount="indefinite" '
                 f'values="0;1;1;0" keyTimes="0;0.06;0.9;1"/></circle>')
    p.append('</g>')
    p.append(watermark(W, H))
    p.append("</svg>")
    return "\n".join(p)


# --------------------------------------------------------------------------------------- roadmap
CHAPTERS = [
    ("Foundations", "Scalability · Availability", "CAP · Consistency · Estimation", "stack-2", "#4F46E5"),
    ("Networking", "TCP/UDP · HTTP · TLS · DNS", "CDN · APIs · Real-time", "world", "#0284C7"),
    ("Load Balancing", "L4 vs L7 · Algorithms", "Health checks · Global LB", "arrows-split-2", "#7C3AED"),
    ("Databases", "SQL vs NoSQL · Indexing", "Replication · Sharding", "database", "#C026D3"),
    ("Caching", "Cache-aside · Eviction", "Invalidation · Redis", "bolt", "#DC2626"),
    ("Messaging", "Queues · Pub/Sub · Kafka", "Outbox · Sagas · Streams", "mail-forward", "#DB2777"),
    ("Distributed Systems", "Consensus · Quorums", "Clocks · Leader election", "topology-star-3", "#EA580C"),
    ("Reliability Patterns", "Rate limiting · Breakers", "Retries · Disaster recovery", "shield-check", "#D97706"),
    ("Architecture Patterns", "CQRS · Event sourcing", "Service mesh · Serverless", "components", "#65A30D"),
    ("Observability", "Logs · Metrics · Traces", "SLOs · Safe deploys", "activity", "#16A34A"),
    ("Security", "AuthN/Z · OAuth · JWT", "TLS · API security", "lock", "#0D9488"),
    ("Case Studies", "URL shortener · Chat · Feed", "YouTube · Uber · Payments", "briefcase", "#0891B2"),
]


def _bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(1, n + 1):
        t = i / n
        mt = 1 - t
        out.append((mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
                    mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def roadmap():
    W = 1200
    cols, cw, ch, gx = 4, 236, 112, 44
    x0 = (W - (cols * cw + (cols - 1) * gx)) / 2
    rows_y = [175, 335, 495]
    H = rows_y[-1] + ch / 2 + 70
    centers = []
    for i in range(len(CHAPTERS)):
        r, c = divmod(i, cols)
        if r % 2:
            c = cols - 1 - c
        centers.append((x0 + c * (cw + gx) + cw / 2, rows_y[r]))

    left, right = centers[0][0], centers[3][0]
    y0, y1, y2 = rows_y
    loop = 190
    start_x, end_x = 20, W - 20
    d = (f"M{start_x} {y0} H{right} C{right + loop} {y0} {right + loop} {y1} {right} {y1} "
         f"H{left} C{left - loop} {y1} {left - loop} {y2} {left} {y2} H{end_x}")

    # sample the route so each card lights up when the marker passes it
    pts = [(start_x, y0), (right, y0)]
    pts += _bezier((right, y0), (right + loop, y0), (right + loop, y1), (right, y1))
    pts += [(left, y1)]
    pts += _bezier((left, y1), (left - loop, y1), (left - loop, y2), (left, y2))
    pts += [(end_x, y2)]
    dense = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        steps = max(1, int(math.dist(a, b) // 6))
        for k in range(1, steps + 1):
            dense.append((a[0] + (b[0] - a[0]) * k / steps, a[1] + (b[1] - a[1]) * k / steps))
    cum = [0.0]
    for a, b in zip(dense, dense[1:]):
        cum.append(cum[-1] + math.dist(a, b))
    total = cum[-1]

    def frac_at(cx, cy):
        best = min(range(len(dense)), key=lambda i: math.dist(dense[i], (cx, cy)))
        return cum[best] / total

    DUR = 26.0
    extra_style = (f".hl{{animation:hl {DUR}s linear infinite}}"
                   "@keyframes hl{0%{stroke-opacity:0}1%{stroke-opacity:1}6%{stroke-opacity:1}10%,100%{stroke-opacity:0}}")
    p = [svg_open(W, int(H), "System design learning path",
                  "Twelve chapters in reading order, from foundations to case studies.", extra_style=extra_style)]
    p.append('<g class="drift"><circle cx="1050" cy="120" r="260" fill="url(#blobA)"/></g>')
    p.append('<g class="drift2"><circle cx="160" cy="520" r="220" fill="url(#blobB)"/></g>')
    p.append('<g class="fade">' + T(x0, 58, "The learning path", 26, "#0F172A", 800, extra=' letter-spacing="-.5"')
             + T(x0, 84, "12 chapters, best read in order. Low-level design (OOP, SOLID, patterns) runs alongside as its own track.",
                 13.5, "#64748B", 500) + '</g>')

    p.append(f'<path id="route" d="{d}" fill="none" stroke="#E2E8F0" stroke-width="10" stroke-linecap="round"/>')
    p.append(f'<path class="flow" d="{d}" fill="none" stroke="#A5B4FC" stroke-width="2.4" stroke-linecap="round"/>')

    p.append(f'<circle r="13" fill="#6366F1" opacity=".3" filter="url(#glow)"><animateMotion dur="{DUR}s" repeatCount="indefinite"><mpath href="#route"/></animateMotion></circle>')
    p.append(f'<circle r="6.5" fill="#4F46E5" stroke="#FFFFFF" stroke-width="2.5"><animateMotion dur="{DUR}s" repeatCount="indefinite"><mpath href="#route"/></animateMotion></circle>')
    for i, ((title, l1, l2, icon, color), (cx, cy)) in enumerate(zip(CHAPTERS, centers)):
        x, y = cx - cw / 2, cy - ch / 2
        f = frac_at(cx, cy)
        p.append(f'<g class="fade" style="animation-delay:{0.08 * i:.2f}s">')
        p.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/></g>')
        p.append(f'<rect class="hl" style="animation-delay:{f * DUR - 0.6:.2f}s" x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" '
                 f'fill="none" stroke="{color}" stroke-opacity="0" stroke-width="3"/>')
        p.append(f'<rect x="{x + 16}" y="{y + 16}" width="40" height="40" rx="11" fill="{color}"/>')
        p.append(glyph(icon, x + 24, y + 24, 24))
        p.append(T(x + 68, y + 31, f"CHAPTER {i + 1}", 10.5, color, 750, extra=' letter-spacing="1.2"'))
        p.append(T(x + 68, y + 51, title, 16, "#0F172A", 750))
        p.append(T(x + 16, y + 80, l1, 12, "#475569", 500))
        p.append(T(x + 16, y + 98, l2, 12, "#475569", 500))
        p.append('</g>')

    p.append(watermark(W, H))
    p.append("</svg>")
    return "\n".join(p)


# --------------------------------------------------------------------------------------- framework
def framework():
    steps = [("Clarify", "requirements", "~5 min", "target"), ("Estimate", "scale", "~5 min", "activity"),
             ("Define", "API + data model", "~5 min", "route"), ("Draw", "high-level design", "~10 min", "sitemap"),
             ("Deep-dive", "bottlenecks, failures", "~15 min", "hierarchy-3"), ("Wrap up", "trade-offs", "~5 min", "school")]
    colors = ["#4F46E5", "#4361EE", "#2D7FF0", "#0EA5E9", "#0891B2", "#0D9488"]
    W, H = 1200, 210
    n = len(steps)
    cw, gap = 168, 28
    x0 = (W - (n * cw + (n - 1) * gap)) / 2
    DUR = 9.0
    step_t = DUR / n
    on = 100 / n
    extra_style = (f".act{{animation:act {DUR}s ease-in-out infinite}}"
                   f"@keyframes act{{0%{{opacity:0}}2%,{on * 0.9:.1f}%{{opacity:1}}{on * 1.15:.1f}%,100%{{opacity:0}}}}")
    p = [svg_open(W, H, "The six-step system design interview framework",
                  "Clarify requirements, estimate scale, define the API and data model, draw the design, deep-dive, wrap up.",
                  extra_style=extra_style)]
    p.append('<g class="drift"><circle cx="1050" cy="40" r="180" fill="url(#blobA)"/></g>')
    p.append('<g class="drift2"><circle cx="120" cy="200" r="150" fill="url(#blobB)"/></g>')
    cy = 100
    for i, ((a, b, tm, icon), c) in enumerate(zip(steps, colors)):
        x = x0 + i * (cw + gap)
        p.append(f'<g class="fade" style="animation-delay:{0.1 * i:.1f}s">')
        p.append(f'<g filter="url(#sh)"><rect x="{x}" y="{cy - 62}" width="{cw}" height="124" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/></g>')
        p.append(f'<rect class="act" style="animation-delay:{i * step_t:.2f}s" x="{x}" y="{cy - 62}" width="{cw}" height="124" rx="16" '
                 f'fill="{c}" fill-opacity=".06" stroke="{c}" stroke-width="2.5" opacity="0"/>')
        p.append(f'<rect x="{x + 14}" y="{cy - 48}" width="36" height="36" rx="10" fill="{c}"/>')
        p.append(glyph(icon, x + 21, cy - 41, 22))
        p.append(T(x + 60, cy - 34, f"STEP {i + 1}", 10.5, c, 800, extra=' letter-spacing="1.3"'))
        p.append(T(x + 60, cy - 17, tm, 11, "#64748B", 600))
        p.append(T(x + 14, cy + 20, a, 18, "#0F172A", 800))
        p.append(T(x + 14, cy + 41, b, 12, "#475569", 500))
        p.append('</g>')
        if i < n - 1:
            ax = x + cw + gap / 2
            p.append(f'<path class="flow" d="M{ax - 9} {cy} H{ax + 5}" stroke="#A5B4FC" stroke-width="2"/>')
            p.append(f'<path d="M{ax + 1} {cy - 5} L{ax + 7} {cy} L{ax + 1} {cy + 5}" fill="none" stroke="#818CF8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(T(W / 2, H - 18, "≈ 45 minutes: agree on what to build, size it, sketch it, then go deep where it matters.",
               12.5, "#64748B", 500, "middle"))
    p.append(watermark(W, H))
    p.append("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "roadmap.svg").write_text(roadmap())
    (OUT / "framework.svg").write_text(framework())
    print("wrote", *(f.name for f in sorted(OUT.glob("*.svg"))))
