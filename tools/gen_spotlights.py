
"""Generates featured-project banners (light + dark SVGs) for 5 apps.
Run:  python3 tools/gen_spotlights.py

Output:
    assets/masrofy-dark.svg
    assets/masrofy-light.svg
    assets/card-invesier-dark.svg
    assets/card-invesier-light.svg
    assets/card-dalel-dark.svg
    assets/card-dalel-light.svg
    assets/card-bookly-dark.svg
    assets/card-bookly-light.svg
    assets/card-food_ninja-dark.svg
    assets/card-food_ninja-light.svg

Self-hosted SVG, CSS-only animation, switched off for prefers-reduced-motion.
Each app has its own motif (coins, candles, pyramids, books, food),
phone palette and layout.
"""

import os
from html import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
ARFONT = "'Aref Ruqaa', 'Amiri', 'Noto Naskh Arabic', 'Traditional Arabic', serif"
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

REDUCED = """
@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; }
}
"""

# Phone screen palettes copied from each app's real look.
# Same palettes are used in light and dark banners.

SP_MASROFY = dict(
    screen="#0B1410", scard="#13221B", sline="#22362C",
    stext="#EAF1EC", smuted="#93A59A"
)

SP_DALEL = dict(
    screen="#FAF3EA", scard="#FFFFFF", sline="#EADFCB",
    stext="#4A2C17", smuted="#8A6F58"
)

SP_BOOKLY = dict(
    screen="#150F2B", scard="#201845", sline="#33295E",
    stext="#F1ECFF", smuted="#A79ED0"
)

SP_FOOD = dict(
    screen="#0A0F0C", scard="#141C17", sline="#233028",
    stext="#ECF7EF", smuted="#9DB3A5"
)

APPS = [
    dict(
        slug="masrofy",
        name="Masrofy",
        ar="مصروفي",
        tag="Your money, in one simple place.",
        desc=[
            "Track income, expenses, debts and savings goals in an",
            "Arabic-first personal finance app built with Flutter."
        ],
        feats=[
            ("Smart tracking", "Income, expenses and daily totals at a glance."),
            ("Debts & goals", "Stay on top of what you owe and what you save."),
            ("Arabic & English", "Localized with Easy Localization.")
        ],
        stack=["Flutter", "Cubit", "GoRouter", "Easy Localization"],
        acc=["#34D399", "#10B981", "#FACC15"],
        hero=["#047857", "#10B981"],
        fc=["#10B981", "#FACC15", "#14B8A6"],
        logo="wallet",
        motif="coins",
        spal=SP_MASROFY,
        layout="pair",
        screens=[
            (
                "dash",
                dict(
                    rtl=True,
                    hi="مرحبا بك في مصروفي",
                    title="الملخص المالي",
                    lab="إجمالي الرصيد",
                    val="4,900",
                    unit="ج.م",
                    sub="إجمالي الدخل 19,500",
                    tiles=["الأهداف", "الديون", "دخل", "مصروف"],
                    rows=[
                        ("مصاريف اليوم", "6,000", "#F87171"),
                        ("دخل الشهر", "10,900", "#34D399")
                    ]
                )
            ),
            (
                "list",
                dict(
                    rtl=True,
                    title="المعاملات",
                    sub="هذا الشهر",
                    rows=[
                        ("راتب", "دخل", "+10,906", "#34D399", "#10B981"),
                        ("تسوق", "مصروف", "-4,000", "#F87171", "#FACC15"),
                        ("مواصلات", "مصروف", "-1,000", "#F87171", "#06B6D4"),
                        ("فواتير", "مصروف", "-1,000", "#F87171", "#8B5CF6")
                    ]
                )
            )
        ]
    ),

    dict(
        slug="invesier",
        name="Invesier",
        ar=None,
        tag="Invest smarter, one tap at a time.",
        desc=[
            "A modern investing app built with Flutter: typed state,",
            "typed routing and smooth, polished animations."
        ],
        feats=[
            ("Portfolio overview", "Balance, performance and a clean watchlist."),
            ("Typed state & routing", "Riverpod code generation with AutoRoute."),
            ("Polished motion", "Advanced animations and live API data via Dio.")
        ],
        stack=[
            "Flutter", "Riverpod (codegen)", "AutoRoute",
            "Dio", "Animations", "Light & Dark"
        ],
        acc=["#14B8A6", "#0EA5E9", "#6366F1"],
        hero=["#0F766E", "#4F46E5"],
        fc=["#22C55E", "#13B9FD", "#F59E0B"],
        logo="chart",
        motif="candles",
        spal=None,
        layout="pair",
        screens=[
            (
                "dash",
                dict(
                    hi="Good morning",
                    title="Portfolio",
                    lab="Total balance",
                    val="$12,480",
                    sub="▲ 4.2% this week",
                    tiles=None,
                    rows=[
                        ("Gold", "+1.8%", "#16A34A"),
                        ("Tech fund", "+3.4%", "#16A34A"),
                        ("Bonds", "-0.6%", "#DC2626")
                    ]
                )
            ),
            (
                "list",
                dict(
                    title="Leaderboard",
                    sub="Compete for rewards",
                    rows=[
                        ("Sara M.", "Top investor", "+12.4%", "#16A34A", "#14B8A6"),
                        ("Omar K.", "Rank 2", "+9.8%", "#16A34A", "#0EA5E9"),
                        ("Lina A.", "Rank 3", "+7.1%", "#16A34A", "#6366F1"),
                        ("You", "Rank 12", "+3.4%", "#16A34A", "#F59E0B")
                    ]
                )
            )
        ]
    ),

    dict(
        slug="dalel",
        name="Dalel",
        ar=None,
        tag="Explore history, one era at a time.",
        desc=[
            "An interactive history app: eras, figures, wars and books,",
            "with sign-in powered by Firebase."
        ],
        feats=[
            ("Historical eras", "Ancient Egypt, the Islamic era and more."),
            ("Figures & wars", "Characters, battles and souvenirs to explore."),
            ("History books", "Browse books alongside each period.")
        ],
        stack=["Flutter", "Cubit", "Firebase", "GetIt"],
        acc=["#F59E0B", "#D97706", "#B45309"],
        hero=["#92400E", "#D97706"],
        fc=["#F59E0B", "#D97706", "#8B5CF6"],
        logo="pyramid",
        motif="pyramids",
        spal=SP_DALEL,
        layout="pair",
        screens=[
            (
                "list",
                dict(
                    title="Dalel",
                    sub="Historical periods",
                    chips=["Ancient Egypt", "Islamic Era"],
                    rows=[
                        ("The Hyksos Invasion", "War", "", "#D97706", "#D97706"),
                        ("Battle of Megiddo", "War", "", "#D97706", "#B45309"),
                        ("Saladin", "Character", "", "#D97706", "#F59E0B"),
                        ("Napoleon", "Character", "", "#D97706", "#92400E")
                    ]
                )
            ),
            (
                "list",
                dict(
                    title="About Saladin",
                    sub="Historical character",
                    rows=[
                        ("Early life", "Born in Tikrit", "", "#D97706", "#F59E0B"),
                        ("Campaigns", "Hattin, 1187", "", "#D97706", "#B45309"),
                        ("Legacy", "Ayyubid dynasty", "", "#D97706", "#D97706")
                    ]
                )
            )
        ]
    ),

    dict(
        slug="bookly",
        name="Bookly",
        ar=None,
        tag="Your next book is here.",
        desc=[
            "Discover and preview free books with Clean Architecture,",
            "BLoC and the Google Books API."
        ],
        feats=[
            ("Browse & search", "Thousands of free books from Google Books."),
            ("Details & preview", "Ratings, page counts and a built-in preview."),
            ("Dark mode", "Comfortable reading, day and night.")
        ],
        stack=["Flutter", "BLoC", "GetIt", "GoRouter"],
        acc=["#A78BFA", "#7C3AED", "#6366F1"],
        hero=["#5B21B6", "#8B5CF6"],
        fc=["#8B5CF6", "#6366F1", "#F59E0B"],
        logo="book",
        motif="books",
        spal=SP_BOOKLY,
        layout="fan3",
        screens=[
            (
                "list",
                dict(
                    title="Newest Books",
                    sub="Free to read",
                    search=True,
                    rows=[
                        ("Magic of Computer Science", "Donald Kossmann", "4.5 ★", "#F59E0B", "#06B6D4"),
                        ("Future of Computing", "U.S. Congress", "4.5 ★", "#F59E0B", "#8B5CF6"),
                        ("CS Education, 21st Century", "Tony Greening", "4.5 ★", "#F59E0B", "#6366F1")
                    ]
                )
            ),
            (
                "list",
                dict(
                    title="Explore Books",
                    sub="By category",
                    chips=["Psychology", "Art", "Biography"],
                    rows=[
                        ("Positive Psychology", "Mangal S.K.", "4.5 ★", "#F59E0B", "#10B981"),
                        ("Oxford Handbook", "David H. Barlow", "4.5 ★", "#F59E0B", "#EC4899"),
                        ("Psychology", "C. H. Judd", "4.5 ★", "#F59E0B", "#F59E0B")
                    ]
                )
            ),
            (
                "detail",
                dict(
                    cover=["#B45309", "#FBBF24"],
                    title="Book details",
                    sub="Free · Preview available",
                    stats=[
                        ("4.5 ★", "rating"),
                        ("288", "pages"),
                        ("120", "count")
                    ],
                    btn="Preview"
                )
            )
        ]
    ),

    dict(
        slug="food_ninja",
        name="Food Ninja",
        ar=None,
        tag="Deliver your favorite food.",
        desc=[
            "A food and grocery delivery app with smooth navigation,",
            "OTP sign-in and a polished dark and light UI."
        ],
        feats=[
            ("Food & grocery", "Beverages, groceries and daily deals."),
            ("Cart & checkout", "Product details, basket and order flow."),
            ("Arabic | English", "Bilingual, with light and dark modes.")
        ],
        stack=["Flutter", "Riverpod", "AutoRoute", "Dio"],
        acc=["#4ADE80", "#22C55E", "#F59E0B"],
        hero=["#15803D", "#22C55E"],
        fc=["#22C55E", "#F59E0B", "#06B6D4"],
        logo="food",
        motif="food",
        spal=SP_FOOD,
        layout="fan3",
        screens=[
            (
                "list",
                dict(
                    title="Find Your Favorite Food",
                    sub="What do you want to order?",
                    search=True,
                    chips=["Beverages", "Groceries"],
                    rows=[
                        ("Pepsi Can", "330ml", "$4.99", "#4ADE80", "#06B6D4"),
                        ("Coca Cola Can", "325ml", "$4.99", "#4ADE80", "#EF4444")
                    ]
                )
            ),
            (
                "list",
                dict(
                    title="My Cart",
                    sub="3 items",
                    rows=[
                        ("Beef Bone", "1kg", "$4.99", "#4ADE80", "#EF4444"),
                        ("Broiler Chicken", "1kg", "$4.99", "#4ADE80", "#F59E0B"),
                        ("Egg Chicken Red", "1pcs", "$1.99", "#4ADE80", "#FACC15")
                    ]
                )
            ),
            (
                "detail",
                dict(
                    cover=["#B91C1C", "#F87171"],
                    title="Red Apple",
                    sub="1kg, Price",
                    stats=[
                        ("1kg", "weight"),
                        ("4.9", "rating"),
                        ("$4.99", "price")
                    ],
                    btn="Add to basket"
                )
            )
        ]
    ),
]


# ---------- background motifs ----------
# Drawn behind the phones, inside the rounded clip.

def motif(kind, a):
    c0, c1, c2 = a["acc"]
    s = []

    if kind == "coins":
        for i, (x, y, r, sym) in enumerate([
            (690, 84, 26, "$"),
            (1128, 70, 18, "ج"),
            (668, 400, 22, "ج"),
            (1150, 330, 30, "$"),
            (905, 532, 16, "$"),
            (1060, 20, 14, "ج")
        ]):
            cls = "float" if i % 2 else "float2"

            s.append(
                f'<g class="{cls}" opacity=".55">'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c2}" fill-opacity=".22" stroke="{c2}" stroke-opacity=".7" stroke-width="2"/>'
                f'<circle cx="{x}" cy="{y}" r="{r*.72}" fill="none" stroke="{c2}" stroke-opacity=".5"/>'
                f'<text x="{x}" y="{y+r*.36}" text-anchor="middle" font-family="{ARUI}" font-size="{r*1.05}" font-weight="800" fill="{c2}">{sym}</text>'
                f'</g>'
            )

        for x, y, rot in [(610, 300, -12), (1120, 480, 10)]:
            s.append(
                f'<g transform="translate({x} {y}) rotate({rot})" opacity=".5">'
                f'<rect width="48" height="62" rx="7" fill="{c0}" fill-opacity=".14" stroke="{c0}" stroke-opacity=".6" stroke-width="2"/>'
                f'<rect x="9" y="12" width="30" height="4" rx="2" fill="{c0}" fill-opacity=".7"/>'
                f'<rect x="9" y="24" width="22" height="4" rx="2" fill="{c0}" fill-opacity=".5"/>'
                f'<rect x="9" y="36" width="26" height="4" rx="2" fill="{c0}" fill-opacity=".5"/>'
                f'</g>'
            )

    elif kind == "candles":
        hs = [60, 90, 70, 120, 100, 150, 130, 180, 160, 210, 190, 240, 220, 270]

        for i, h in enumerate(hs):
            x, up = 640 + i * 40, i % 3 != 1
            col = c0 if up else c2
            y = 548 - h

            s.append(
                f'<line x1="{x+7}" y1="{y-18}" x2="{x+7}" y2="{y+h*.6+12}" stroke="{col}" stroke-opacity=".35"/>'
                f'<rect x="{x}" y="{y}" width="14" height="{h*.6}" rx="3" fill="{col}" fill-opacity=".22"/>'
            )

        s.append(
            f'<path d="M620 470 L760 440 L860 455 L980 380 L1090 395 L1190 300" '
            f'fill="none" stroke="{c0}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="6 6"/>'
        )

    elif kind == "pyramids":
        s.append(
            f'<circle class="shine" cx="1040" cy="150" r="120" fill="{c0}" fill-opacity=".16"/>'
            f'<circle cx="1040" cy="150" r="64" fill="{c0}" fill-opacity=".22"/>'
        )

        for pts, o in [
            ("470,560 600,400 730,560", .30),
            ("640,560 740,450 840,560", .22),
            ("380,560 450,470 520,560", .20)
        ]:
            s.append(
                f'<polygon points="{pts}" fill="{c0}" fill-opacity="{o}" stroke="{c1}" stroke-opacity=".5" stroke-width="2"/>'
            )

        s.append(
            f'<polygon points="600,400 730,560 660,560" fill="{c2}" fill-opacity=".18"/>'
        )

        for i in range(10):
            s.append(
                f'<rect x="{610+i*26}" y="26" width="14" height="14" rx="3" fill="none" stroke="{c1}" stroke-opacity=".35"/>'
            )

    elif kind == "books":
        cols = [c1, c2, c0, "#F59E0B", "#EC4899", "#06B6D4"]
        x, i = -10, 0

        while x < 1210:
            w = 20 + (i * 7) % 16
            h = 34 + (i * 13) % 26

            s.append(
                f'<rect x="{x}" y="{560-h}" width="{w}" height="{h+4}" rx="3" fill="{cols[i%6]}" fill-opacity=".38" stroke="{cols[i%6]}" stroke-opacity=".7"/>'
                f'<rect x="{x+4}" y="{560-h+8}" width="{w-8}" height="3" fill="#fff" fill-opacity=".35"/>'
            )

            x += w + 3
            i += 1

        for bx, by, rot in [(660, 50, -14), (1120, 430, 12)]:
            s.append(
                f'<g class="float" opacity=".5" transform="translate({bx} {by}) rotate({rot})">'
                f'<g fill="none" stroke="{c0}" stroke-width="3" stroke-linejoin="round">'
                f'<path d="M-30 -20 H-4 Q0 -20 0 -16 V22 Q0 18 -4 18 H-30 Z"/>'
                f'<path d="M30 -20 H4 Q0 -20 0 -16 V22 Q0 18 4 18 H30 Z"/>'
                f'</g></g>'
            )

    elif kind == "food":
        leaf = "M0 0 C 18 -34 62 -34 80 0 C 62 34 18 34 0 0 Z"

        for x, y, rot, sc_ in [
            (640, 60, -30, .9),
            (1110, 24, 40, .8),
            (640, 440, 25, 1.0),
            (1130, 520, -150, .9),
            (900, 20, 10, .6)
        ]:
            s.append(
                f'<g class="float2" opacity=".5">'
                f'<g transform="translate({x} {y}) rotate({rot}) scale({sc_})">'
                f'<path d="{leaf}" fill="{c1}" fill-opacity=".35" stroke="{c1}" stroke-opacity=".8" stroke-width="2"/>'
                f'<path d="M4 0 H76" stroke="{c1}" stroke-opacity=".7"/>'
                f'</g></g>'
            )

        for x, y, r in [(690, 500, 22), (1150, 200, 18)]:
            s.append(
                f'<g class="float" opacity=".55">'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EF4444" fill-opacity=".45" stroke="#EF4444" stroke-opacity=".8" stroke-width="2"/>'
                f'<path d="M{x-7} {y-r+2} Q{x} {y-r-10} {x+7} {y-r+2}" fill="none" stroke="{c1}" stroke-width="3" stroke-linecap="round"/>'
                f'</g>'
            )

        s.append(
            f'<g opacity=".5">'
            f'<circle cx="1085" cy="520" r="18" fill="{c2}" fill-opacity=".3" stroke="{c2}" stroke-width="2"/>'
            f'<circle cx="1085" cy="520" r="9" fill="none" stroke="{c2}" stroke-opacity=".7"/>'
            f'</g>'
        )

    return "".join(s)


def defs(t, a):
    return f"""<defs>
  <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{a['acc'][0]}"/>
    <stop offset=".55" stop-color="{a['acc'][1]}"/>
    <stop offset="1" stop-color="{a['acc'][2]}"/>
  </linearGradient>

  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{a['hero'][0]}"/>
    <stop offset="1" stop-color="{a['hero'][1]}"/>
  </linearGradient>

  <radialGradient id="g1">
    <stop offset="0" stop-color="{a['acc'][1]}" stop-opacity="{t['glow_o']}"/>
    <stop offset="1" stop-color="{a['acc'][1]}" stop-opacity="0"/>
  </radialGradient>

  <radialGradient id="g2">
    <stop offset="0" stop-color="{a['acc'][2]}" stop-opacity="{t['glow_o']}"/>
    <stop offset="1" stop-color="{a['acc'][2]}" stop-opacity="0"/>
  </radialGradient>

  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_o']}"/>
  </pattern>

  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".28"/>
  </filter>
</defs>"""


# ---------- phone screens ----------

def nav(sx, sy, sw, sh, sc, u, a):
    ny = sy + sh - 30 * u

    p = [
        f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{sc["scard"]}"/>'
    ]

    for i in range(5):
        nx = sx + sw * (i + .5) / 5

        if i == 0:
            p.append(
                f'<rect x="{nx-11*u}" y="{ny+6*u}" width="{22*u}" height="{11*u}" '
                f'rx="{5.5*u}" fill="{a["acc"][1]}" fill-opacity=".22"/>'
            )

        p.append(
            f'<circle cx="{nx}" cy="{ny+11.5*u}" r="{3*u}" '
            f'fill="{a["acc"][1] if i == 0 else sc["smuted"]}"/>'
        )

        p.append(
            f'<rect x="{nx-7*u}" y="{ny+20*u}" width="{14*u}" height="{2.4*u}" '
            f'rx="{1.2*u}" fill="{sc["smuted"]}" fill-opacity=".6"/>'
        )

    return p


def row(cx, cw, ty, u, sc, title, sub, right, rcol, thumb, h=27, rtl=False):
    ff = ARUI if rtl else FONT

    if rtl:
        tx, anc = cx + cw - 30 * u, "end"
        thx = cx + cw - 23 * u
        rx, ranc = cx + 8 * u, "start"
    else:
        tx, anc = cx + 30 * u, "start"
        thx = cx + 6 * u
        rx, ranc = cx + cw - 8 * u, "end"

    p = [
        f'<rect x="{cx}" y="{ty}" width="{cw}" height="{h*u}" '
        f'rx="{8*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',

        f'<rect x="{thx}" y="{ty+(h-17)/2*u}" width="{17*u}" '
        f'height="{17*u}" rx="{5*u}" fill="{thumb}" fill-opacity=".85"/>',

        f'<text x="{tx}" y="{ty+(h/2-1 if sub else h/2+2.5)*u}" '
        f'text-anchor="{anc}" font-family="{ff}" font-size="{6.8*u}" '
        f'font-weight="700" fill="{sc["stext"]}">{escape(title)}</text>'
    ]

    if sub:
        p.append(
            f'<text x="{tx}" y="{ty+(h/2+7)*u}" text-anchor="{anc}" '
            f'font-family="{ff}" font-size="{5.4*u}" fill="{sc["smuted"]}">'
            f'{escape(sub)}</text>'
        )

    if right:
        p.append(
            f'<text x="{rx}" y="{ty+(h/2+3)*u}" text-anchor="{ranc}" '
            f'font-family="{FONT}" font-size="{7*u}" font-weight="700" '
            f'fill="{rcol}">{escape(right)}</text>'
        )

    return p


def screen_list(sx, sy, sw, sh, sc, a, s):
    u = sw / 200
    cx = sx + 12 * u
    cw = sw - 24 * u
    yy = sy + 26 * u

    rtl = s.get("rtl")
    ff = ARUI if rtl else FONT
    X = cx + cw if rtl else cx
    an = "end" if rtl else "start"

    p = [
        f'<text x="{X}" y="{yy+10*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{11*u}" font-weight="800" fill="{sc["stext"]}">'
        f'{escape(s["title"])}</text>',

        f'<text x="{X}" y="{yy+22*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{6.4*u}" fill="{sc["smuted"]}">{escape(s["sub"])}</text>'
    ]

    yy += 32 * u

    if s.get("search"):
        ix = cx + cw - 10 * u if rtl else cx + 10 * u
        bx = cx + cw - 69 * u if rtl else cx + 19 * u

        p += [
            f'<rect x="{cx}" y="{yy}" width="{cw}" height="{19*u}" '
            f'rx="{9*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',

            f'<circle cx="{ix}" cy="{yy+9.5*u}" r="{3.2*u}" '
            f'fill="none" stroke="{sc["smuted"]}" stroke-width="{1.2*u}"/>',

            f'<rect x="{bx}" y="{yy+8*u}" width="{50*u}" height="{3*u}" '
            f'rx="{1.5*u}" fill="{sc["smuted"]}" fill-opacity=".5"/>'
        ]

        yy += 26 * u

    if s.get("chips"):
        xx = cx

        for i, c in enumerate(s["chips"]):
            w = len(c) * 3.9 * u + 14 * u
            x0 = (xx - w) if rtl else xx

            if rtl:
                xx = cx + cw if i == 0 else xx

            p += [
                f'<rect x="{x0}" y="{yy}" width="{w}" height="{15*u}" '
                f'rx="{7.5*u}" fill="{a["acc"][1] if i == 0 else sc["scard"]}" '
                f'stroke="{a["acc"][1] if i == 0 else sc["sline"]}"/>',

                f'<text x="{x0+w/2}" y="{yy+10*u}" text-anchor="middle" '
                f'font-family="{ff}" font-size="{6*u}" font-weight="600" '
                f'fill="{"#fff" if i == 0 else sc["stext"]}">{escape(c)}</text>'
            ]

            xx = x0 - 5 * u if rtl else xx + w + 5 * u

        yy += 22 * u

    for i, r in enumerate(s["rows"]):
        p += row(
            cx, cw, yy + i * 33 * u, u, sc,
            *r, rtl=rtl
        )

    return p + nav(sx, sy, sw, sh, sc, u, a)


def screen_dash(sx, sy, sw, sh, sc, a, s):
    u = sw / 200
    cx = sx + 12 * u
    cw = sw - 24 * u
    yy = sy + 26 * u

    rtl = s.get("rtl")
    ff = ARUI if rtl else FONT
    X = cx + cw if rtl else cx
    an = "end" if rtl else "start"
    av = sx + 22 * u if rtl else sx + sw - 22 * u

    p = [
        f'<text x="{X}" y="{yy+8*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{7*u}" fill="{sc["smuted"]}">{escape(s["hi"])}</text>',

        f'<text x="{X}" y="{yy+21*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{12*u}" font-weight="800" fill="{sc["stext"]}">'
        f'{escape(s["title"])}</text>',

        f'<circle cx="{av}" cy="{yy+13*u}" r="{9*u}" '
        f'fill="{a["acc"][1]}" fill-opacity=".2"/>'
    ]

    yy += 32 * u
    hh = 78 * u
    hx = cx + cw - 11 * u if rtl else cx + 11 * u

    p += [
        f'<rect x="{cx}" y="{yy}" width="{cw}" height="{hh}" '
        f'rx="{12*u}" fill="url(#hero)"/>',

        f'<text x="{hx}" y="{yy+17*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{7*u}" fill="#fff" fill-opacity=".85">{escape(s["lab"])}</text>',

        f'<text x="{hx}" y="{yy+35*u}" text-anchor="{an}" font-family="{FONT}" '
        f'font-size="{15*u}" font-weight="800" fill="#fff">{escape(s["val"])}</text>',

        f'<text x="{hx}" y="{yy+47*u}" text-anchor="{an}" font-family="{ff}" '
        f'font-size="{6.2*u}" fill="#fff" fill-opacity=".9">{escape(s["sub"])}</text>',

        f'<path class="line" d="M{cx+11*u} {yy+68*u} L{cx+40*u} {yy+60*u} '
        f'L{cx+66*u} {yy+64*u} L{cx+96*u} {yy+54*u} '
        f'L{cx+122*u} {yy+58*u} L{cx+cw-11*u} {yy+46*u}" '
        f'fill="none" stroke="#fff" stroke-width="{2*u}" '
        f'stroke-linecap="round" stroke-linejoin="round" '
        f'pathLength="1" stroke-dasharray="1"/>'
    ]

    if rtl and s.get("unit"):
        p.append(
            f'<text x="{hx-len(s["val"])*8.3*u-4*u}" y="{yy+35*u}" '
            f'text-anchor="end" font-family="{ff}" font-size="{8*u}" '
            f'font-weight="700" fill="#fff" fill-opacity=".9">'
            f'{escape(s["unit"])}</text>'
        )

    yy += hh + 12 * u

    if s.get("tiles"):
        tw = (cw - 3 * 6 * u) / 4

        for i, tl in enumerate(s["tiles"]):
            tx = cx + ((3 - i) if rtl else i) * (tw + 6 * u)

            p += [
                f'<rect x="{tx}" y="{yy}" width="{tw}" height="{38*u}" '
                f'rx="{9*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',

                f'<rect x="{tx+tw/2-8*u}" y="{yy+6*u}" width="{16*u}" '
                f'height="{16*u}" rx="{5*u}" fill="{a["acc"][1]}" fill-opacity=".2"/>',

                f'<circle cx="{tx+tw/2}" cy="{yy+14*u}" r="{3*u}" '
                f'fill="{a["acc"][1]}"/>',

                f'<text x="{tx+tw/2}" y="{yy+32*u}" text-anchor="middle" '
                f'font-family="{ff}" font-size="{5.6*u}" font-weight="700" '
                f'fill="{sc["stext"]}">{escape(tl)}</text>'
            ]

        yy += 46 * u

    else:
        p.append(
            f'<text x="{X}" y="{yy+4*u}" text-anchor="{an}" font-family="{ff}" '
            f'font-size="{8*u}" font-weight="700" fill="{sc["stext"]}">'
            f'Watchlist</text>'
        )
        yy += 10 * u

    for i, (nm, val, col) in enumerate(s["rows"]):
        p += row(
            cx, cw, yy + i * 30 * u, u, sc,
            nm, "", val, col, a["acc"][1],
            h=25, rtl=rtl
        )

    return p + nav(sx, sy, sw, sh, sc, u, a)


def screen_detail(sx, sy, sw, sh, sc, a, s):
    u = sw / 200
    cx = sx + 12 * u
    cw = sw - 24 * u
    yy = sy + 30 * u
    mid = sx + sw / 2

    c0, c1 = s["cover"]

    p = [
        f'<rect x="{mid-36*u}" y="{yy}" width="{72*u}" height="{98*u}" '
        f'rx="{7*u}" fill="{c0}"/>',

        f'<rect x="{mid-36*u}" y="{yy+50*u}" width="{72*u}" height="{48*u}" '
        f'rx="{7*u}" fill="{c1}" fill-opacity=".55"/>',

        f'<circle cx="{mid}" cy="{yy+36*u}" r="{14*u}" '
        f'fill="#fff" fill-opacity=".3"/>',

        f'<text x="{mid}" y="{yy+120*u}" text-anchor="middle" '
        f'font-family="{FONT}" font-size="{10*u}" font-weight="800" '
        f'fill="{sc["stext"]}">{escape(s["title"])}</text>',

        f'<text x="{mid}" y="{yy+132*u}" text-anchor="middle" '
        f'font-family="{FONT}" font-size="{6*u}" fill="{sc["smuted"]}">'
        f'{escape(s["sub"])}</text>'
    ]

    for i, (v, l) in enumerate(s["stats"]):
        x = cx + cw * (i + .5) / 3

        p += [
            f'<text x="{x}" y="{yy+152*u}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="{8*u}" font-weight="800" '
            f'fill="{sc["stext"]}">{escape(v)}</text>',

            f'<text x="{x}" y="{yy+162*u}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="{5.4*u}" '
            f'fill="{sc["smuted"]}">{escape(l)}</text>'
        ]

    for i, w in enumerate([1, .92, .6]):
        p.append(
            f'<rect x="{cx}" y="{yy+174*u+i*8*u}" '
            f'width="{cw*w}" height="{3.2*u}" rx="{1.6*u}" '
            f'fill="{sc["smuted"]}" fill-opacity=".35"/>'
        )

    p += [
        f'<rect x="{cx}" y="{yy+206*u}" width="{cw}" height="{20*u}" '
        f'rx="{10*u}" fill="{a["acc"][1]}"/>',

        f'<text x="{mid}" y="{yy+219*u}" text-anchor="middle" '
        f'font-family="{FONT}" font-size="{7.4*u}" font-weight="700" '
        f'fill="#fff">{escape(s["btn"])}</text>'
    ]

    return p + nav(sx, sy, sw, sh, sc, u, a)


SCREENS = {
    "dash": screen_dash,
    "list": screen_list,
    "detail": screen_detail
}


def phone(t, x, y, w, dark, a, spec):
    sc = dict(THEMES["dark" if dark else "light"])

    if a.get("spal"):
        sc.update(a["spal"])

    h = w * 2.05
    r = w * .14
    pad = w * .045

    sx, sy = x + pad, y + pad
    sw, sh = w - 2 * pad, h - 2 * pad
    u = sw / 200

    body = SCREENS[spec[0]](sx, sy, sw, sh, sc, a, spec[1])
    cid = f"ph{int(x)}"

    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
        f'rx="{r}" fill="{t["phone"]}" filter="url(#shadow)"/>'

        f'<clipPath id="{cid}">'
        f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" '
        f'rx="{r-pad}"/>'
        f'</clipPath>'

        f'<g clip-path="url(#{cid})">'
        f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" '
        f'fill="{sc["screen"]}"/>'
        + "".join(body)
        + '</g>'

        f'<rect x="{sx+sw/2-18*u}" y="{sy+6*u}" '
        f'width="{36*u}" height="{8*u}" rx="{4*u}" '
        f'fill="{t["phone"]}"/>'
    )


def phones(t, a):
    sc = a["screens"]
    dark = t is THEMES["dark"]

    if a["layout"] == "fan3":
        return (
            f'<g class="float2">'
            f'<g transform="rotate(-8 785 305)">'
            f'{phone(t, 690, 112, 190, dark, a, sc[1])}'
            f'</g></g>'

            f'<g class="float2">'
            f'<g transform="rotate(8 1085 305)">'
            f'{phone(t, 990, 112, 190, dark, a, sc[2])}'
            f'</g></g>'

            f'<g class="float">'
            f'{phone(t, 830, 48, 215, dark, a, sc[0])}'
            f'</g>'
        )

    return (
        f'<g class="float">'
        f'{phone(t, 745, 40, 225, dark, a, sc[0])}'
        f'</g>'

        f'<g class="float2">'
        f'{phone(t, 925, 86, 225, not dark, a, sc[1])}'
        f'</g>'
    )


LOGOS = {
    "wallet": (
        '<rect x="-19" y="-13" width="38" height="26" rx="6"/>'
        '<path d="M8 -3 H19 V6 H8 A4.5 4.5 0 0 1 8 -3Z"/>'
    ),
    "chart": (
        '<path d="M-18 14 L-6 0 L4 8 L18 -14"/>'
        '<path d="M8 -14 H18 V-4"/>'
    ),
    "pyramid": (
        '<path d="M-20 14 L0 -16 L20 14 Z"/>'
        '<path d="M-9 14 L0 0 L9 14"/>'
    ),
    "book": (
        '<path d="M-19 -13 H-3 Q0 -13 0 -9 V15 Q0 11 -3 11 H-19 Z"/>'
        '<path d="M19 -13 H3 Q0 -13 0 -9 V15 Q0 11 3 11 H19 Z"/>'
    ),
    "food": (
        '<circle r="16"/>'
        '<path d="M-5 -8 V8 M5 -8 V8 M-5 0 H5"/>'
    )
}


def banner(t, a):
    W, H = 1200, 560

    chip_svg = []
    xx, cy = 64, 462

    for c in a["stack"]:
        w = len(c) * 8.4 + 26

        if xx + w > 650:
            xx, cy = 64, cy + 40

        chip_svg.append(
            f'<rect x="{xx}" y="{cy}" width="{w}" height="30" '
            f'rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'

            f'<text x="{xx+w/2}" y="{cy+20}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="13.5" font-weight="600" '
            f'fill="{t["text"]}">{escape(c)}</text>'
        )

        xx += w + 8

    feat_svg = []

    for i, (title, d) in enumerate(a["feats"]):
        fy = 284 + i * 56
        col = a["fc"][i]

        feat_svg.append(
            f'<g class="fadein" style="animation-delay:{.2+i*.15}s">'
            f'<rect x="64" y="{fy}" width="40" height="40" rx="12" '
            f'fill="{col}" fill-opacity=".16"/>'

            f'<circle cx="84" cy="{fy+20}" r="7" fill="{col}"/>'

            f'<text x="120" y="{fy+17}" font-family="{FONT}" '
            f'font-size="18" font-weight="700" fill="{t["text"]}">'
            f'{escape(title)}</text>'

            f'<text x="120" y="{fy+38}" font-family="{FONT}" '
            f'font-size="15" fill="{t["muted"]}">{escape(d)}</text>'
            f'</g>'
        )

    ar = (
        f'<text x="646" y="152" text-anchor="end" '
        f'font-family="{ARFONT}" font-size="50" font-weight="700" '
        f'fill="{a["acc"][0]}">{a["ar"]}</text>'
        if a["ar"] else ""
    )

    name_sz = 48 if len(a["name"]) < 10 else 44

    return f"""<svg xmlns="http://www.w3.org/2000/svg"
    width="{W}" height="{H}" viewBox="0 0 {W} {H}"
    role="img" aria-labelledby="t d">

<title id="t">{escape(a['name'])} — featured project</title>

<desc id="d">
{escape(a['name'])}: {escape(a['tag'])} {escape(' '.join(a['desc']))}
</desc>

<style>
    .float {{ animation: float 6s ease-in-out infinite; }}
    .float2 {{ animation: float 7s ease-in-out -3s infinite; }}
    .fadein {{ animation: fadein .8s ease-out both; }}
    .shine {{ animation: shine 5s ease-in-out infinite; }}
    .line {{ animation: draw 3s ease-out both; }}

    @keyframes float {{
        0%, 100% {{ transform: translateY(0); }}
        50% {{ transform: translateY(-12px); }}
    }}

    @keyframes fadein {{
        from {{ transform: translateY(8px); }}
        to {{ transform: none; }}
    }}

    @keyframes shine {{
        0%, 100% {{ opacity: .55; }}
        50% {{ opacity: 1; }}
    }}

    @keyframes draw {{
        from {{ stroke-dashoffset: 1; }}
        to {{ stroke-dashoffset: 0; }}
    }}

    {REDUCED}
</style>

{defs(t, a)}

<rect width="{W}" height="{H}" rx="24"
      fill="{t['card']}" stroke="{t['border']}"/>

<clipPath id="clip">
    <rect width="{W}" height="{H}" rx="24"/>
</clipPath>

<g clip-path="url(#clip)">
    <rect width="{W}" height="{H}" fill="url(#grid)"/>

    <circle class="shine" cx="930" cy="250" r="330"
            fill="url(#g1)"/>

    <circle class="shine" cx="1150" cy="520" r="200"
            fill="url(#g2)"/>

    {motif(a['motif'], a)}
</g>

<g class="fadein">
    <rect x="64" y="52" width="170" height="28"
          rx="14" fill="url(#acc)"/>

    <text x="149" y="71" text-anchor="middle"
          font-family="{FONT}" font-size="13"
          font-weight="700" fill="#fff"
          letter-spacing="1">FEATURED PROJECT</text>

    <rect x="64" y="104" width="76" height="76"
          rx="20" fill="url(#hero)"/>

    <g transform="translate(102 142)"
       fill="none" stroke="#fff" stroke-width="5"
       stroke-linecap="round" stroke-linejoin="round">
        {LOGOS[a['logo']]}
    </g>

    <text x="160" y="152" font-family="{FONT}"
          font-size="{name_sz}" font-weight="800"
          fill="{t['text']}" letter-spacing="-1">
        {escape(a['name'])}
    </text>

    {ar}

    <text x="162" y="178" font-family="{FONT}"
          font-size="17" font-weight="600"
          fill="{a['acc'][1]}">
        {escape(a['tag'])}
    </text>

    <text x="64" y="224" font-family="{FONT}"
          font-size="17" fill="{t['muted']}">
        {escape(a['desc'][0])}
    </text>

    <text x="64" y="246" font-family="{FONT}"
          font-size="17" fill="{t['muted']}">
        {escape(a['desc'][1])}
    </text>
</g>

{''.join(feat_svg)}
{''.join(chip_svg)}
{phones(t, a)}

</svg>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)

    for app in APPS:
        prefix = (
            app["slug"]
            if app["slug"] == "masrofy"
            else f"card-{app['slug']}"
        )

        for mode, theme in THEMES.items():
            filename = f"{prefix}-{mode}.svg"
            filepath = os.path.join(OUT, filename)

            with open(filepath, "w", encoding="utf-8") as file:
                file.write(banner(theme, app))

            print(f"Generated: {filename}")

    print("All project banners generated successfully.")
