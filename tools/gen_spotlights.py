"""Generates featured-project banners (light + dark SVGs) for 5 apps."""
import os
from html import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
ARUI = "'Segoe UI', Tahoma, 'Noto Naskh Arabic', 'Geeza Pro', Arial, sans-serif"

THEMES = {
    "dark": dict(
        card="#161B22", border="#30363D", text="#E6EDF3",
        muted="#8B949E", soft="#21262D", grid="#FFFFFF",
        grid_o="0.035", glow_o="0.55", chip="#21262D",
        phone="#0B0C10", screen="#0E0F13", scard="#16171D",
        sline="#2A2D37", stext="#ECEDF3", smuted="#A2A6B6"
    ),
    "light": dict(
        card="#F6F8FA", border="#D0D7DE", text="#1F2328",
        muted="#59636E", soft="#EAEEF2", grid="#1F2328",
        grid_o="0.045", glow_o="0.28", chip="#EAEEF2",
        phone="#1F2328", screen="#F6F7FB", scard="#FFFFFF",
        sline="#E3E4ED", stext="#13141A", smuted="#575B6A"
    ),
}

REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"

SP_MASROFY = dict(screen="#0B1410", scard="#13221B", sline="#22362C", stext="#EAF1EC", smuted="#93A59A")
SP_DALEL = dict(screen="#FAF3EA", scard="#FFFFFF", sline="#EADFCB", stext="#4A2C17", smuted="#8A6F58")
SP_BOOKLY = dict(screen="#150F2B", scard="#201845", sline="#33295E", stext="#F1ECFF", smuted="#A79ED0")
SP_FOOD = dict(screen="#0A0F0C", scard="#141C17", sline="#233028", stext="#ECF7EF", smuted="#9DB3A5")

APPS = [
    dict(
        slug="masrofy", name="Masrofy", ar="مصروفي",
        tag="Your money, in one simple place.",
        desc=["Track income, expenses, debts and savings goals in an", "Arabic-first personal finance app built with Flutter."],
        feats=[("Smart tracking", "Income, expenses and daily totals at a glance."), ("Debts & goals", "Stay on top of what you owe and what you save."), ("Arabic & English", "Localized with Easy Localization.")],
        stack=["Flutter", "Cubit", "GoRouter", "Easy Localization"],
        acc=["#34D399", "#10B981", "#FACC15"], hero=["#047857", "#10B981"],
        spal=SP_MASROFY,
        screens=[
            ("dash", dict(rtl=True, hi="مرحبا بك في مصروفي", title="الملخص المالي", lab="إجمالي الرصيد", val="4,900 ج.م", sub="إجمالي الدخل 19,500",
                          rows=[("مصاريف اليوم", "6,000", "#F87171"), ("دخل الشهر", "10,900", "#34D399")])),
            ("list", dict(rtl=True, title="المعاملات", sub="هذا الشهر",
                          rows=[("راتب", "دخل", "+10,906", "#34D399"), ("تسوق", "مصروف", "-4,000", "#F87171"), ("مواصلات", "مصروف", "-1,000", "#F87171")]))
        ]
    ),
    dict(
        slug="invesier", name="Invesier", ar=None,
        tag="Invest smarter, one tap at a time.",
        desc=["A modern investing app built with Flutter: typed state,", "typed routing and smooth, polished animations."],
        feats=[("Portfolio overview", "Balance, performance and a clean watchlist."), ("Typed state & routing", "Riverpod code generation with AutoRoute."), ("Polished motion", "Advanced animations and live API data via Dio.")],
        stack=["Flutter", "Riverpod", "AutoRoute", "Dio"],
        acc=["#14B8A6", "#0EA5E9", "#6366F1"], hero=["#0F766E", "#4F46E5"],
        spal=None,
        screens=[
            ("dash", dict(hi="Good morning", title="Portfolio", lab="Total balance", val="$12,480", sub="▲ 4.2% this week",
                          rows=[("Gold", "+1.8%", "#16A34A"), ("Tech fund", "+3.4%", "#16A34A")])),
            ("list", dict(title="Leaderboard", sub="Compete for rewards",
                          rows=[("Sara M.", "Top investor", "+12.4%", "#16A34A"), ("Omar K.", "Rank 2", "+9.8%", "#16A34A"), ("Lina A.", "Rank 3", "+7.1%", "#16A34A")]))
        ]
    ),
    dict(
        slug="dalel", name="Dalel", ar=None,
        tag="Explore history, one era at a time.",
        desc=["An interactive history app: eras, figures, wars and books,", "with sign-in powered by Firebase."],
        feats=[("Historical eras", "Ancient Egypt, the Islamic era and more."), ("Figures & wars", "Characters, battles and souvenirs to explore."), ("History books", "Browse books alongside each period.")],
        stack=["Flutter", "Cubit", "Firebase", "GetIt"],
        acc=["#F59E0B", "#D97706", "#B45309"], hero=["#92400E", "#D97706"],
        spal=SP_DALEL,
        screens=[
            ("list", dict(title="Dalel", sub="Historical periods",
                          rows=[("Hyksos Invasion", "War", "", "#D97706"), ("Battle of Megiddo", "War", "", "#D97706"), ("Saladin", "Character", "", "#D97706")])),
            ("list", dict(title="About Saladin", sub="Historical character",
                          rows=[("Early life", "Born in Tikrit", "", "#D97706"), ("Campaigns", "Hattin, 1187", "", "#D97706"), ("Legacy", "Ayyubid dynasty", "", "#D97706")]))
        ]
    ),
    dict(
        slug="bookly", name="Bookly", ar=None,
        tag="Your next book is here.",
        desc=["Discover and preview free books with Clean Architecture,", "BLoC and the Google Books API."],
        feats=[("Browse & search", "Thousands of free books from Google Books."), ("Details & preview", "Ratings, page counts and a built-in preview."), ("Dark mode", "Comfortable reading, day and night.")],
        stack=["Flutter", "BLoC", "GetIt", "GoRouter"],
        acc=["#A78BFA", "#7C3AED", "#6366F1"], hero=["#5B21B6", "#8B5CF6"],
        spal=SP_BOOKLY,
        screens=[
            ("list", dict(title="Newest Books", sub="Free to read",
                          rows=[("Computer Science", "D. Kossmann", "4.5 ★", "#F59E0B"), ("Future Computing", "U.S. Congress", "4.5 ★", "#F59E0B")])),
            ("list", dict(title="Explore Books", sub="By category",
                          rows=[("Psychology", "Mangal S.K.", "4.5 ★", "#F59E0B"), ("Oxford Handbook", "D. Barlow", "4.5 ★", "#F59E0B")]))
        ]
    ),
    dict(
        slug="food_ninja", name="Food Ninja", ar=None,
        tag="Deliver your favorite food.",
        desc=["A food and grocery delivery app with smooth navigation,", "OTP sign-in and a polished dark and light UI."],
        feats=[("Food & grocery", "Beverages, groceries and daily deals."), ("Cart & checkout", "Product details, basket and order flow."), ("Arabic | English", "Bilingual, with light and dark modes.")],
        stack=["Flutter", "Riverpod", "AutoRoute", "Dio"],
        acc=["#4ADE80", "#22C55E", "#F59E0B"], hero=["#15803D", "#22C55E"],
        spal=SP_FOOD,
        screens=[
            ("list", dict(title="Favorite Food", sub="Order now",
                          rows=[("Pepsi Can", "330ml", "$4.99", "#4ADE80"), ("Coca Cola", "325ml", "$4.99", "#4ADE80")])),
            ("list", dict(title="My Cart", sub="3 items",
                          rows=[("Beef Bone", "1kg", "$4.99", "#4ADE80"), ("Broiler Chicken", "1kg", "$4.99", "#4ADE80")]))
        ]
    ),
]


def render_phone(t, app, sc_kind, sc, x, y, w=155):
    sp = app["spal"] or t
    ff = ARUI if sc.get("rtl") else FONT
    h, r, pad = w * 2.02, w * 0.14, w * 0.045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    cx, cw = sx + 10, sw - 20
    yy = sy + 24
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["phone"]}" filter="url(#sh)"/>',
        f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r - pad}" fill="{sp["screen"]}"/>',
        f'<rect x="{sx + sw/2 - 16}" y="{sy + 5}" width="32" height="6" rx="3" fill="{t["phone"]}"/>',
    ]
    if sc_kind == "dash":
        out += [
            f'<text x="{cx}" y="{yy + 7}" font-family="{ff}" font-size="7" fill="{sp["smuted"]}">{escape(sc["hi"])}</text>',
            f'<text x="{cx}" y="{yy + 18}" font-family="{ff}" font-size="10.5" font-weight="700" fill="{sp["stext"]}">{escape(sc["title"])}</text>',
        ]
        yy += 26
        out += [
            f'<rect x="{cx}" y="{yy}" width="{cw}" height="56" rx="10" fill="url(#hero)"/>',
            f'<text x="{cx + 9}" y="{yy + 14}" font-family="{ff}" font-size="6.5" fill="#fff" fill-opacity=".85">{escape(sc["lab"])}</text>',
            f'<text x="{cx + 9}" y="{yy + 29}" font-family="{ff}" font-size="12" font-weight="700" fill="#fff">{escape(sc["val"])}</text>',
            f'<text x="{cx + 9}" y="{yy + 42}" font-family="{ff}" font-size="6" fill="#D1FAE5">{escape(sc["sub"])}</text>',
        ]
        yy += 66
        for i, (r_title, r_val, r_col) in enumerate(sc["rows"]):
            ry = yy + i * 26
            out += [
                f'<rect x="{cx}" y="{ry}" width="{cw}" height="21" rx="6" fill="{sp["scard"]}" stroke="{sp["sline"]}"/>',
                f'<text x="{cx + 8}" y="{ry + 13}" font-family="{ff}" font-size="6.5" font-weight="600" fill="{sp["stext"]}">{escape(r_title)}</text>',
                f'<text x="{cx + cw - 8}" y="{ry + 13}" text-anchor="end" font-family="{ff}" font-size="6.5" font-weight="700" fill="{r_col}">{escape(r_val)}</text>',
            ]
    else:
        out += [
            f'<text x="{cx}" y="{yy + 10}" font-family="{ff}" font-size="10.5" font-weight="700" fill="{sp["stext"]}">{escape(sc["title"])}</text>',
            f'<text x="{cx}" y="{yy + 21}" font-family="{ff}" font-size="7" fill="{sp["smuted"]}">{escape(sc["sub"])}</text>',
        ]
        yy += 30
        for i, row in enumerate(sc["rows"]):
            r_title, r_sub, r_val, r_col = row
            ry = yy + i * 32
            out += [
                f'<rect x="{cx}" y="{ry}" width="{cw}" height="26" rx="7" fill="{sp["scard"]}" stroke="{sp["sline"]}"/>',
                f'<text x="{cx + 8}" y="{ry + 11}" font-family="{ff}" font-size="6.8" font-weight="700" fill="{sp["stext"]}">{escape(r_title)}</text>',
                f'<text x="{cx + 8}" y="{ry + 20}" font-family="{ff}" font-size="5.8" fill="{sp["smuted"]}">{escape(r_sub)}</text>',
                f'<text x="{cx + cw - 8}" y="{ry + 15}" text-anchor="end" font-family="{ff}" font-size="6.8" font-weight="700" fill="{r_col}">{escape(r_val)}</text>',
            ]
    return "\n".join(out)


def render_banner(t, app):
    W, H = 1200, 380
    c0, c1, c2 = app["acc"]
    h0, h1 = app["hero"]
    title_txt = f"{app['name']} · {app['ar']}" if app.get("ar") else app["name"]

    feats_svg = []
    for i, (ft, fd) in enumerate(app["feats"]):
        fy = 188 + i * 34
        feats_svg.append(
            f'<circle cx="64" cy="{fy - 4}" r="4.5" fill="{c0}"/>'
            f'<text x="78" y="{fy}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["text"]}">{escape(ft)}:</text>'
            f'<text x="{86 + len(ft) * 8.2}" y="{fy}" font-family="{FONT}" font-size="14.5" fill="{t["muted"]}">{escape(fd)}</text>'
        )

    chips_svg, xx = [], 58
    for s in app["stack"]:
        cw = len(s) * 8 + 24
        chips_svg.append(
            f'<rect x="{xx}" y="310" width="{cw}" height="28" rx="14" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{xx + cw/2}" y="328" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["text"]}">{escape(s)}</text>'
        )
        xx += cw + 8

    p1 = render_phone(t, app, app["screens"][0][0], app["screens"][0][1], 830, 34, 155)
    p2 = render_phone(t, app, app["screens"][1][0], app["screens"][1][1], 975, 58, 155)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(app['name'])}">
<style>
  .f1 {{ animation: fl 6s ease-in-out infinite; }}
  .f2 {{ animation: fl 7s ease-in-out -2s infinite; }}
  @keyframes fl {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
  {REDUCED}
</style>
<defs>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{c0}"/><stop offset=".5" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>
  </linearGradient>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{h0}"/><stop offset="1" stop-color="{h1}"/>
  </linearGradient>
  <radialGradient id="gl"><stop offset="0" stop-color="{c0}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{c0}" stop-opacity="0"/></radialGradient>
  <pattern id="gr" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_o']}"/>
  </pattern>
  <filter id="sh" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#000" flood-opacity=".3"/>
  </filter>
</defs>
<rect width="{W}" height="{H}" rx="24" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="cl"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#cl)">
  <rect width="{W}" height="{H}" fill="url(#gr)"/>
  <circle cx="960" cy="190" r="260" fill="url(#gl)"/>
</g>
<text x="58" y="72" font-family="{ARUI}" font-size="38" font-weight="800" fill="{t['text']}">{escape(title_txt)}</text>
<text x="58" y="102" font-family="{FONT}" font-size="18" font-weight="600" fill="{c0}">{escape(app['tag'])}</text>
<text x="58" y="134" font-family="{FONT}" font-size="15.5" fill="{t['muted']}">{escape(app['desc'][0])}</text>
<text x="58" y="156" font-family="{FONT}" font-size="15.5" fill="{t['muted']}">{escape(app['desc'][1])}</text>
{''.join(feats_svg)}
{''.join(chips_svg)}
<g clip-path="url(#cl)">
  <g class="f1">{p1}</g>
  <g class="f2">{p2}</g>
</g>
</svg>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for mode, t in THEMES.items():
        for app in APPS:
            prefix = "masrofy" if app["slug"] == "masrofy" else f"card-{app['slug']}"
            fname = f"{prefix}-{mode}.svg"
            with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
                f.write(render_banner(t, app))
    print("Generated spotlights:", sorted(os.listdir(OUT)))
