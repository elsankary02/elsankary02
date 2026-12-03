"""Generates the profile README artwork (light + dark SVGs) for elsankary02.

Run:  python3 tools/gen_assets.py
All images are self-hosted SVGs (no third-party image services). Animations are
CSS-only and switch off when the viewer prefers reduced motion.
"""
import os
from html import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
NAME = "Mohamed Ibrahim"
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": dict(bg="#0D1117", card="#161B22", border="#30363D", text="#E6EDF3", muted="#8B949E",
                 soft="#21262D", grid="#FFFFFF", grid_o="0.035", glow_o="0.55", chip="#21262D",
                 phone="#0B0C10", screen="#0E0F13", scard="#16171D", sline="#2A2D37",
                 stext="#ECEDF3", smuted="#A2A6B6"),
    "light": dict(bg="#FFFFFF", card="#F6F8FA", border="#D0D7DE", text="#1F2328", muted="#59636E",
                  soft="#EAEEF2", grid="#1F2328", grid_o="0.045", glow_o="0.28", chip="#EAEEF2",
                  phone="#1F2328", screen="#F6F7FB", scard="#FFFFFF", sline="#E3E4ED",
                  stext="#13141A", smuted="#575B6A"),
}
ACCENT = ["#02569B", "#13B9FD", "#06B6D4"]  # Flutter blues

REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def defs(t):
    return f"""
<defs>
  <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#13B9FD"/><stop offset=".55" stop-color="#6366F1"/><stop offset="1" stop-color="#06B6D4"/>
  </linearGradient>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0369A1"/><stop offset="1" stop-color="#4F46E5"/>
  </linearGradient>
  <radialGradient id="g1"><stop offset="0" stop-color="#13B9FD" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="#13B9FD" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2"><stop offset="0" stop-color="#6366F1" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="#6366F1" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_o']}"/>
  </pattern>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".28"/>
  </filter>
</defs>"""


def phone(t, x, y, w, sc):
    """Phone mockup with a simple investment-style home screen (demo data)."""
    h, r, pad = w * 2.05, w * 0.14, w * 0.045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    u = sw / 200
    cx, cw = sx + 12 * u, sw - 24 * u
    yy = sy + 26 * u
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["phone"]}" filter="url(#shadow)"/>',
         f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r - pad}" fill="{sc["screen"]}"/>',
         f'<rect x="{sx + sw/2 - 18*u}" y="{sy + 6*u}" width="{36*u}" height="{8*u}" rx="{4*u}" fill="{t["phone"]}"/>',
         f'<text x="{cx}" y="{yy + 8*u}" font-family="{FONT}" font-size="{7.5*u}" fill="{sc["smuted"]}">Good morning</text>',
         f'<text x="{cx}" y="{yy + 21*u}" font-family="{FONT}" font-size="{12*u}" font-weight="700" fill="{sc["stext"]}">Portfolio</text>',
         f'<circle cx="{sx + sw - 22*u}" cy="{yy + 13*u}" r="{9*u}" fill="#13B9FD" fill-opacity=".18"/>',
         f'<text x="{sx + sw - 22*u}" y="{yy + 17*u}" text-anchor="middle" font-family="{FONT}" font-size="{10*u}" font-weight="700" fill="#0284C7">M</text>']
    yy += 32 * u
    hh = 78 * u
    p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{hh}" rx="{12*u}" fill="url(#hero)"/>',
          f'<text x="{cx + 11*u}" y="{yy + 17*u}" font-family="{FONT}" font-size="{7*u}" fill="#fff" fill-opacity=".85">Total balance</text>',
          f'<text x="{cx + 11*u}" y="{yy + 34*u}" font-family="{FONT}" font-size="{14*u}" font-weight="700" fill="#fff">$12,480</text>',
          f'<text x="{cx + 11*u}" y="{yy + 46*u}" font-family="{FONT}" font-size="{6.5*u}" fill="#A7F3D0">▲ 4.2% this week</text>',
          f'<path class="line" d="M{cx + 11*u} {yy + 68*u} L{cx + 40*u} {yy + 60*u} L{cx + 66*u} {yy + 64*u} L{cx + 96*u} {yy + 54*u} '
          f'L{cx + 122*u} {yy + 58*u} L{cx + cw - 11*u} {yy + 46*u}" fill="none" stroke="#fff" stroke-width="{2*u}" '
          f'stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>']
    yy += hh + 12 * u
    p.append(f'<text x="{cx}" y="{yy + 4*u}" font-family="{FONT}" font-size="{8*u}" font-weight="700" fill="{sc["stext"]}">Watchlist</text>')
    yy += 10 * u
    for i, (nm, val, col) in enumerate([("Gold", "+1.8%", "#16A34A"), ("Tech fund", "+3.4%", "#16A34A"), ("Bonds", "-0.6%", "#DC2626")]):
        ty = yy + i * 30 * u
        p += [f'<rect x="{cx}" y="{ty}" width="{cw}" height="{25*u}" rx="{8*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
              f'<circle cx="{cx + 14*u}" cy="{ty + 12.5*u}" r="{6*u}" fill="#13B9FD" fill-opacity=".2"/>',
              f'<text x="{cx + 26*u}" y="{ty + 15.5*u}" font-family="{FONT}" font-size="{7*u}" font-weight="600" fill="{sc["stext"]}">{nm}</text>',
              f'<text x="{cx + cw - 9*u}" y="{ty + 15.5*u}" text-anchor="end" font-family="{FONT}" font-size="{7*u}" font-weight="700" fill="{col}">{val}</text>']
    ny = sy + sh - 30 * u
    p.append(f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{sc["scard"]}"/>')
    for i in range(5):
        nx = sx + sw * (i + 0.5) / 5
        if i == 0:
            p.append(f'<rect x="{nx - 11*u}" y="{ny + 6*u}" width="{22*u}" height="{11*u}" rx="{5.5*u}" fill="#13B9FD" fill-opacity=".22"/>')
        p.append(f'<circle cx="{nx}" cy="{ny + 11.5*u}" r="{3*u}" fill="{"#0284C7" if i == 0 else sc["smuted"]}"/>')
        p.append(f'<rect x="{nx - 7*u}" y="{ny + 20*u}" width="{14*u}" height="{2.4*u}" rx="{1.2*u}" fill="{sc["smuted"]}" fill-opacity=".6"/>')
    return "\n".join(p)


def header(t):
    W, H = 1200, 340
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">{NAME} — Flutter Developer</title>
<desc id="d">Hi, I'm {NAME}, a Flutter developer from Mansoura, Egypt who builds clean, fast mobile apps.</desc>
<style>
  .blob1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
  .blob2 {{ animation: drift2 18s ease-in-out infinite alternate; }}
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -2s infinite; }}
  .pulse {{ animation: pulse 2s ease-in-out infinite; }}
  .caret {{ animation: blink 1.1s steps(1) infinite; }}
  .fadein {{ animation: fadein .9s ease-out both; }}
  .line {{ animation: draw 3s ease-out both; }}
  @keyframes drift1 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(-60px,30px); }} }}
  @keyframes drift2 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(50px,-30px); }} }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-10px); }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes fadein {{ from {{ transform: translateY(10px); }} to {{ transform: none; }} }}
  @keyframes draw {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
  {REDUCED}
</style>
{defs(t)}
<rect width="{W}" height="{H}" rx="24" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <circle class="blob1" cx="930" cy="80" r="260" fill="url(#g1)"/>
  <circle class="blob2" cx="1080" cy="320" r="220" fill="url(#g2)"/>
</g>
<g class="fadein">
  <rect x="72" y="52" width="292" height="30" rx="15" fill="{t['soft']}" stroke="{t['border']}"/>
  <circle class="pulse" cx="90" cy="67" r="5" fill="#22C55E"/>
  <text x="104" y="72" font-family="{FONT}" font-size="14" font-weight="600" fill="{t['text']}">Flutter Developer · Mansoura, Egypt</text>
  <text x="70" y="150" font-family="{FONT}" font-size="54" font-weight="800" fill="{t['text']}" letter-spacing="-1">Hi, I'm <tspan fill="url(#acc)">{escape(NAME)}</tspan></text>
  <text x="72" y="196" font-family="{FONT}" font-size="22" fill="{t['muted']}">I turn UI designs into smooth, responsive mobile apps.</text>
  <rect x="72" y="222" width="56" height="4" rx="2" fill="url(#acc)"/>
</g>
<text x="72" y="262" font-family="{MONO}" font-size="19" fill="{t['muted']}"><tspan fill="#13B9FD">&gt;</tspan> Flutter · Dart · Clean Architecture · BLoC · Riverpod<tspan class="caret" fill="#6366F1" font-weight="700"> _</tspan></text>
<g clip-path="url(#clip)">
<g class="float">{phone(t, 880, 36, 150, THEMES["dark"])}</g>
<g class="float2">{phone(t, 1000, 70, 150, THEMES["light"])}</g>
</g>
</svg>"""


def spotlight(t):
    W, H = 1200, 560
    chips = ["Flutter", "Riverpod (codegen)", "AutoRoute", "Dio", "Animations", "Light & Dark"]
    xx, cy, chip_svg = 64, 462, []
    for c in chips:
        w = len(c) * 8.4 + 26
        if xx + w > 650:
            xx, cy = 64, cy + 40
        chip_svg.append(f'<rect x="{xx}" y="{cy}" width="{w}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                        f'<text x="{xx + w/2}" y="{cy + 20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{t["text"]}">{escape(c)}</text>')
        xx += w + 8
    feats = [("#22C55E", "Portfolio overview", "Balance, performance and a clean watchlist."),
             ("#13B9FD", "Typed state & routing", "Riverpod code generation with AutoRoute."),
             ("#F59E0B", "Polished motion", "Advanced animations and live API data via Dio.")]
    feat_svg = []
    for i, (col, title, desc) in enumerate(feats):
        fy = 284 + i * 56
        feat_svg.append(
            f'<g class="fadein" style="animation-delay:{.2 + i*.15}s">'
            f'<rect x="64" y="{fy}" width="40" height="40" rx="12" fill="{col}" fill-opacity=".16"/>'
            f'<circle cx="84" cy="{fy + 20}" r="7" fill="{col}"/>'
            f'<text x="120" y="{fy + 17}" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["text"]}">{escape(title)}</text>'
            f'<text x="120" y="{fy + 38}" font-family="{FONT}" font-size="15" fill="{t["muted"]}">{escape(desc)}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Invesier — featured project</title>
<desc id="d">Invesier is a Flutter investment app built with Riverpod code generation, AutoRoute, Dio and advanced animations.</desc>
<style>
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -3s infinite; }}
  .fadein {{ animation: fadein .8s ease-out both; }}
  .shine {{ animation: shine 5s ease-in-out infinite; }}
  .line {{ animation: draw 3s ease-out both; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-12px); }} }}
  @keyframes fadein {{ from {{ transform: translateY(8px); }} to {{ transform: none; }} }}
  @keyframes shine {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
  @keyframes draw {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
  {REDUCED}
</style>
{defs(t)}
<rect width="{W}" height="{H}" rx="24" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <circle class="shine" cx="930" cy="250" r="330" fill="url(#g1)"/>
  <circle class="shine" cx="1150" cy="520" r="200" fill="url(#g2)"/>
</g>
<g class="fadein">
  <rect x="64" y="52" width="170" height="28" rx="14" fill="url(#acc)"/>
  <text x="149" y="71" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#fff" letter-spacing="1">FEATURED PROJECT</text>
  <rect x="64" y="104" width="76" height="76" rx="20" fill="url(#hero)"/>
  <path d="M88 156 L102 140 L114 148 L128 126" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="160" y="152" font-family="{FONT}" font-size="48" font-weight="800" fill="{t['text']}" letter-spacing="-1">Invesier</text>
  <text x="162" y="178" font-family="{FONT}" font-size="17" font-weight="600" fill="url(#acc)">Invest smarter, one tap at a time.</text>
  <text x="64" y="224" font-family="{FONT}" font-size="17" fill="{t['muted']}">A professional, dynamic investment app built with Flutter —</text>
  <text x="64" y="246" font-family="{FONT}" font-size="17" fill="{t['muted']}">clean architecture, typed state and smooth animations.</text>
</g>
{''.join(feat_svg)}
{''.join(chip_svg)}
<g class="float">{phone(t, 745, 40, 225, THEMES["light"])}</g>
<g class="float2">{phone(t, 925, 86, 225, THEMES["dark"])}</g>
</svg>"""


PROJECTS = [
    ("masrofy", "Masrofy", "Personal Finance", [
    "Track income, expenses, debts,",
    "and savings in one simple place."
    ], ["Flutter", "Cubit", "GoRouter", "Easy Localization"], "#10B981", "wallet"),

    ("dalel", "Dalel", "Historical Exploration", [
        "Explore historical eras, figures, wars,",
        "and books in an interactive experience."
    ], ["Flutter", "Cubit", "Firebase", "GetIt"], "#D97706", "history"),

    ("bookly", "Bookly", "Book Exploration", [
        "Discover books with Clean Architecture,",
        "BLoC and the Google Books API."
    ], ["Flutter", "BLoC", "GetIt", "GoRouter"], "#6366F1", "book"),

    ("food_ninja", "Food Ninja", "Food Delivery", [
        "A food delivery experience with smooth",
        "navigation and a polished mobile UI."
    ], ["Flutter", "AutoRoute", "Dio"], "#F59E0B", "food"),
]

ICONS = {
    "wallet": lambda c: (
    f'<rect x="-15" y="-11" width="30" height="22" rx="4" fill="{c}"/>'
    f'<path d="M8 -4 H16 V5 H8 A4.5 4.5 0 0 1 8 -4Z" fill="#fff"/>'
    f'<circle cx="10" cy="0.5" r="1.5" fill="{c}"/>'),
    "history": lambda c: (
        f'<path d="M-15 12 V-8 L0 -16 L15 -8 V12 Z" fill="{c}"/>'
        f'<path d="M-7 12 V-2 H7 V12 M-3 -2 V-9 H3 V-2" '
        f'fill="none" stroke="#fff" stroke-width="2"/>'),
    "book": lambda c: f'<path d="M-15 -12 h12 a4 4 0 0 1 3 2 a4 4 0 0 1 3 -2 h12 v26 h-12 a3 3 0 0 0 -3 2 a3 3 0 0 0 -3 -2 h-12 z" fill="{c}"/><path d="M0 -10 v26" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>',
    "food": lambda c: f'<circle r="13" fill="{c}"/><circle r="7" fill="#fff" fill-opacity=".6"/>',
    "cloud": lambda c: f'<circle cx="-5" cy="2" r="8" fill="{c}"/><circle cx="6" cy="-2" r="10" fill="{c}"/><rect x="-14" y="2" width="30" height="9" rx="4.5" fill="{c}"/>',
    "news": lambda c: f'<rect x="-14" y="-13" width="28" height="26" rx="4" fill="{c}"/><rect x="-9" y="-7" width="18" height="3" rx="1.5" fill="#fff"/><rect x="-9" y="-1" width="18" height="3" rx="1.5" fill="#fff" fill-opacity=".7"/><rect x="-9" y="5" width="11" height="3" rx="1.5" fill="#fff" fill-opacity=".7"/>',
    "cup": lambda c: f'<path d="M-12 -8 h22 v12 a9 9 0 0 1 -9 9 h-4 a9 9 0 0 1 -9 -9 z" fill="{c}"/><path d="M10 -4 h3 a4 4 0 0 1 0 8 h-3" fill="none" stroke="{c}" stroke-width="3"/>',
}


def card(t, slug, title, kind, lines, stack, color, icon):
    W, H = 580, 210
    darker = {"#6366F1": "#4F46E5", "#F59E0B": "#B45309", "#06B6D4": "#0E7490", "#10B981": "#047857", "#B45309": "#92400E"}
    label = color if t is THEMES["dark"] else darker.get(color, color)
    chips, xx = [], 32
    for s in stack:
        w = len(s) * 7.6 + 22
        chips.append(f'<rect x="{xx}" y="160" width="{w}" height="26" rx="13" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                     f'<text x="{xx + w/2}" y="177.5" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["text"]}">{escape(s)}</text>')
        xx += w + 6
    desc = "".join(f'<text x="32" y="{114 + i*22}" font-family="{FONT}" font-size="15" fill="{t["muted"]}">{escape(l)}</text>' for i, l in enumerate(lines))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)} — {escape(' '.join(lines))}">
<style>
  .glow {{ animation: glow 4s ease-in-out infinite; }}
  @keyframes glow {{ 0%,100% {{ opacity: .5; }} 50% {{ opacity: 1; }} }}
  {REDUCED}
</style>
<defs><radialGradient id="cg"><stop offset="0" stop-color="{color}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="20" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath><g clip-path="url(#clip)"><circle class="glow" cx="{W - 40}" cy="20" r="170" fill="url(#cg)"/></g>
<rect x="32" y="28" width="52" height="52" rx="15" fill="{color}" fill-opacity=".15"/>
<g transform="translate(58 54)">{ICONS[icon](color)}</g>
<text x="100" y="52" font-family="{FONT}" font-size="22" font-weight="800" fill="{t['text']}">{escape(title)}</text>
<text x="100" y="74" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{label}">{escape(kind)}</text>
<g transform="translate({W - 56} 40)"><circle r="16" fill="{t['soft']}" stroke="{t['border']}"/><path d="M-4 4 L4 -4 M-3 -4 H4 V3" fill="none" stroke="{t['text']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>
{desc}
{''.join(chips)}
</svg>"""


def footer(t):
    W, H = 1200, 120
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for visiting">
<style>
  .w1 {{ animation: wave 10s linear infinite; }} .w2 {{ animation: wave 14s linear infinite reverse; }}
  @keyframes wave {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-600px); }} }}
  {REDUCED}
</style>
{defs(t)}
<g opacity=".9">
  <path class="w1" d="M0 70 Q150 30 300 70 T600 70 T900 70 T1200 70 T1500 70 T1800 70 V120 H0 Z" fill="url(#acc)" fill-opacity=".35"/>
  <path class="w2" d="M0 85 Q150 55 300 85 T600 85 T900 85 T1200 85 T1500 85 T1800 85 V120 H0 Z" fill="url(#acc)" fill-opacity=".55"/>
</g>
<text x="600" y="40" text-anchor="middle" font-family="{FONT}" font-size="16" fill="{t['muted']}">Thanks for stopping by — let's build something great.</text>
</svg>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for mode, t in THEMES.items():
        files = {f"header-{mode}.svg": header(t), f"invesier-{mode}.svg": spotlight(t), f"footer-{mode}.svg": footer(t)}
        for p in PROJECTS:
            files[f"card-{p[0]}-{mode}.svg"] = card(t, *p)
        for name, svg in files.items():
            with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
                f.write(svg)
    print("ok", sorted(os.listdir(OUT)))
