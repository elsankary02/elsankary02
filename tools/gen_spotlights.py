"""Generates featured-project banners (light + dark SVGs) for 5 apps.
Run:  python3 tools/gen_spotlights.py     ->  assets/<slug>-dark.svg / <slug>-light.svg
Self-hosted SVG, CSS-only animation, switched off for prefers-reduced-motion.
"""
import os
from html import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
ARFONT = "'Aref Ruqaa', 'Amiri', 'Noto Naskh Arabic', 'Traditional Arabic', serif"

THEMES = {
    "dark": dict(card="#161B22", border="#30363D", text="#E6EDF3", muted="#8B949E", soft="#21262D",
                 grid="#FFFFFF", grid_o="0.035", glow_o="0.55", chip="#21262D", phone="#0B0C10",
                 screen="#0E0F13", scard="#16171D", sline="#2A2D37", stext="#ECEDF3", smuted="#A2A6B6"),
    "light": dict(card="#F6F8FA", border="#D0D7DE", text="#1F2328", muted="#59636E", soft="#EAEEF2",
                  grid="#1F2328", grid_o="0.045", glow_o="0.28", chip="#EAEEF2", phone="#1F2328",
                  screen="#F6F7FB", scard="#FFFFFF", sline="#E3E4ED", stext="#13141A", smuted="#575B6A"),
}
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"

APPS = [
 dict(slug="masrofy", name="Masrofy", ar="مصروفي", tag="Your money, in one simple place.",
      desc=["Track income, expenses, debts and savings goals in an", "Arabic-first personal finance app built with Flutter."],
      feats=[("Smart tracking", "Income, expenses and daily totals at a glance."),
             ("Debts & goals", "Stay on top of what you owe and what you save."),
             ("Arabic & English", "Localized with Easy Localization.")],
      stack=["Flutter", "Cubit", "GoRouter", "Easy Localization"],
      acc=["#34D399", "#10B981", "#FACC15"], hero=["#047857", "#10B981"], fc=["#10B981", "#FACC15", "#14B8A6"],
      logo="wallet",
      screens=[("dash", dict(hi="Welcome to Masrofy", title="Summary", lab="Net balance", val="EGP 4,900",
                             sub="▲ Income 19,500 this month",
                             tiles=["Goals", "Debts", "Budget", "Reports"],
                             rows=[("Today's spending", "-6,000", "#DC2626"), ("Net income", "+10,900", "#16A34A")])),
               ("list", dict(title="Transactions", sub="This month",
                             rows=[("Salary", "Income", "+10,906", "#16A34A", "#10B981"), ("Shopping", "Expense", "-4,000", "#DC2626", "#F59E0B"),
                                   ("Transport", "Expense", "-1,000", "#DC2626", "#06B6D4"), ("Bills", "Expense", "-1,000", "#DC2626", "#8B5CF6")]))]),
 dict(slug="invesier", name="Invesier", ar=None, tag="Invest smarter, one tap at a time.",
      desc=["A modern investing app built with Flutter: typed state,", "typed routing and smooth, polished animations."],
      feats=[("Portfolio overview", "Balance, performance and a clean watchlist."),
             ("Typed state & routing", "Riverpod code generation with AutoRoute."),
             ("Polished motion", "Advanced animations and live API data via Dio.")],
      stack=["Flutter", "Riverpod (codegen)", "AutoRoute", "Dio", "Animations", "Light & Dark"],
      acc=["#14B8A6", "#0EA5E9", "#6366F1"], hero=["#0F766E", "#0EA5E9"], fc=["#22C55E", "#13B9FD", "#F59E0B"],
      logo="chart",
      screens=[("dash", dict(hi="Good morning", title="Portfolio", lab="Total balance", val="$12,480",
                             sub="▲ 4.2% this week", tiles=None,
                             rows=[("Gold", "+1.8%", "#16A34A"), ("Tech fund", "+3.4%", "#16A34A"), ("Bonds", "-0.6%", "#DC2626")])),
               ("list", dict(title="Leaderboard", sub="Compete for rewards",
                             rows=[("Sara M.", "Top investor", "+12.4%", "#16A34A", "#14B8A6"), ("Omar K.", "Rank 2", "+9.8%", "#16A34A", "#0EA5E9"),
                                   ("Lina A.", "Rank 3", "+7.1%", "#16A34A", "#6366F1"), ("You", "Rank 12", "+3.4%", "#16A34A", "#F59E0B")]))]),
 dict(slug="dalel", name="Dalel", ar=None, tag="Explore history, one era at a time.",
      desc=["An interactive history app: eras, figures, wars and books,", "with sign-in powered by Firebase."],
      feats=[("Historical eras", "Ancient Egypt, the Islamic era and more."),
             ("Figures & wars", "Characters, battles and souvenirs to explore."),
             ("History books", "Browse books alongside each period.")],
      stack=["Flutter", "Cubit", "Firebase", "GetIt"],
      acc=["#F59E0B", "#D97706", "#B45309"], hero=["#B45309", "#F59E0B"], fc=["#F59E0B", "#D97706", "#8B5CF6"],
      logo="pyramid",
      screens=[("list", dict(title="Dalel", sub="Historical periods", chips=["Ancient Egypt", "Islamic Era"],
                             rows=[("The Hyksos Invasion", "War", "", "#D97706", "#D97706"), ("Battle of Megiddo", "War", "", "#D97706", "#B45309"),
                                   ("Saladin", "Character", "", "#D97706", "#F59E0B"), ("Napoleon", "Character", "", "#D97706", "#92400E")])),
               ("list", dict(title="About Saladin", sub="Historical character", search=False,
                             rows=[("Early life", "Born in Tikrit", "", "#D97706", "#F59E0B"), ("Campaigns", "Hattin, 1187", "", "#D97706", "#B45309"),
                                   ("Legacy", "Ayyubid dynasty", "", "#D97706", "#D97706")]))]),
 dict(slug="bookly", name="Bookly", ar=None, tag="Your next book is here.",
      desc=["Discover and preview free books with Clean Architecture,", "BLoC and the Google Books API."],
      feats=[("Browse & search", "Thousands of free books from Google Books."),
             ("Details & preview", "Ratings, page counts and a built-in preview."),
             ("Dark mode", "Comfortable reading, day and night.")],
      stack=["Flutter", "BLoC", "GetIt", "GoRouter"],
      acc=["#A78BFA", "#7C3AED", "#6366F1"], hero=["#5B21B6", "#8B5CF6"], fc=["#8B5CF6", "#6366F1", "#F59E0B"],
      logo="book",
      screens=[("list", dict(title="Newest Books", sub="Free to read", search=True,
                             rows=[("Magic of Computer Science", "Donald Kossmann", "4.5 ★", "#F59E0B", "#06B6D4"),
                                   ("Future of Computing", "U.S. Congress", "4.5 ★", "#F59E0B", "#8B5CF6"),
                                   ("CS Education, 21st Century", "Tony Greening", "4.5 ★", "#F59E0B", "#6366F1")])),
               ("list", dict(title="Explore Books", sub="By category", chips=["Psychology", "Art", "Biography"],
                             rows=[("Positive Psychology", "Mangal S.K.", "4.5 ★", "#F59E0B", "#10B981"),
                                   ("Oxford Handbook", "David H. Barlow", "4.5 ★", "#F59E0B", "#EC4899"),
                                   ("Psychology", "C. H. Judd", "4.5 ★", "#F59E0B", "#F59E0B")]))]),
 dict(slug="food_ninja", name="Food Ninja", ar=None, tag="Deliver your favorite food.",
      desc=["A food and grocery delivery app with smooth navigation,", "OTP sign-in and a polished dark and light UI."],
      feats=[("Food & grocery", "Beverages, groceries and daily deals."),
             ("Cart & checkout", "Product details, basket and order flow."),
             ("Arabic | English", "Bilingual, with light and dark modes.")],
      stack=["Flutter", "Riverpod", "AutoRoute", "Dio"],
      acc=["#4ADE80", "#22C55E", "#F59E0B"], hero=["#15803D", "#22C55E"], fc=["#22C55E", "#F59E0B", "#06B6D4"],
      logo="food",
      screens=[("list", dict(title="Find Your Favorite Food", sub="What do you want to order?", search=True, chips=["Beverages", "Groceries"],
                             rows=[("Pepsi Can", "330ml", "$4.99", "#16A34A", "#06B6D4"), ("Coca Cola Can", "325ml", "$4.99", "#16A34A", "#DC2626")])),
               ("list", dict(title="My Cart", sub="3 items",
                             rows=[("Beef Bone", "1kg", "$4.99", "#16A34A", "#DC2626"), ("Broiler Chicken", "1kg", "$4.99", "#16A34A", "#F59E0B"),
                                   ("Egg Chicken Red", "1pcs", "$1.99", "#16A34A", "#FACC15")]))]),
]


def defs(t, a):
    return f"""<defs>
  <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a['acc'][0]}"/><stop offset=".55" stop-color="{a['acc'][1]}"/><stop offset="1" stop-color="{a['acc'][2]}"/></linearGradient>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a['hero'][0]}"/><stop offset="1" stop-color="{a['hero'][1]}"/></linearGradient>
  <radialGradient id="g1"><stop offset="0" stop-color="{a['acc'][1]}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{a['acc'][1]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2"><stop offset="0" stop-color="{a['acc'][2]}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{a['acc'][2]}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_o']}"/></pattern>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".28"/></filter>
</defs>"""


def nav(sx, sy, sw, sh, sc, u, a):
    ny = sy + sh - 30 * u
    p = [f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{sc["scard"]}"/>']
    for i in range(5):
        nx = sx + sw * (i + .5) / 5
        if i == 0:
            p.append(f'<rect x="{nx-11*u}" y="{ny+6*u}" width="{22*u}" height="{11*u}" rx="{5.5*u}" fill="{a["acc"][1]}" fill-opacity=".22"/>')
        p.append(f'<circle cx="{nx}" cy="{ny+11.5*u}" r="{3*u}" fill="{a["acc"][1] if i == 0 else sc["smuted"]}"/>')
        p.append(f'<rect x="{nx-7*u}" y="{ny+20*u}" width="{14*u}" height="{2.4*u}" rx="{1.2*u}" fill="{sc["smuted"]}" fill-opacity=".6"/>')
    return p


def row(cx, cw, ty, u, sc, title, sub, right, rcol, thumb, h=27):
    p = [f'<rect x="{cx}" y="{ty}" width="{cw}" height="{h*u}" rx="{8*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
         f'<rect x="{cx+6*u}" y="{ty+(h-17)/2*u}" width="{17*u}" height="{17*u}" rx="{5*u}" fill="{thumb}" fill-opacity=".85"/>',
         f'<text x="{cx+30*u}" y="{ty+(h/2-1)*u}" font-family="{FONT}" font-size="{6.8*u}" font-weight="700" fill="{sc["stext"]}">{escape(title)}</text>',
         f'<text x="{cx+30*u}" y="{ty+(h/2+7)*u}" font-family="{FONT}" font-size="{5.4*u}" fill="{sc["smuted"]}">{escape(sub)}</text>']
    if right:
        p.append(f'<text x="{cx+cw-8*u}" y="{ty+(h/2+3)*u}" text-anchor="end" font-family="{FONT}" font-size="{7*u}" font-weight="700" fill="{rcol}">{escape(right)}</text>')
    return p


def screen_list(sx, sy, sw, sh, sc, a, s):
    u = sw / 200; cx = sx + 12 * u; cw = sw - 24 * u; yy = sy + 26 * u
    p = [f'<text x="{cx}" y="{yy+10*u}" font-family="{FONT}" font-size="{11*u}" font-weight="800" fill="{sc["stext"]}">{escape(s["title"])}</text>',
         f'<text x="{cx}" y="{yy+22*u}" font-family="{FONT}" font-size="{6.4*u}" fill="{sc["smuted"]}">{escape(s["sub"])}</text>']
    yy += 32 * u
    if s.get("search"):
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{19*u}" rx="{9*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
              f'<circle cx="{cx+10*u}" cy="{yy+9.5*u}" r="{3.2*u}" fill="none" stroke="{sc["smuted"]}" stroke-width="{1.2*u}"/>',
              f'<rect x="{cx+19*u}" y="{yy+8*u}" width="{50*u}" height="{3*u}" rx="{1.5*u}" fill="{sc["smuted"]}" fill-opacity=".5"/>']
        yy += 26 * u
    if s.get("chips"):
        xx = cx
        for i, c in enumerate(s["chips"]):
            w = len(c) * 3.9 * u + 14 * u
            p += [f'<rect x="{xx}" y="{yy}" width="{w}" height="{15*u}" rx="{7.5*u}" fill="{a["acc"][1] if i == 0 else sc["scard"]}" stroke="{a["acc"][1] if i == 0 else sc["sline"]}"/>',
                  f'<text x="{xx+w/2}" y="{yy+10*u}" text-anchor="middle" font-family="{FONT}" font-size="{6*u}" font-weight="600" fill="{"#fff" if i == 0 else sc["stext"]}">{escape(c)}</text>']
            xx += w + 5 * u
        yy += 22 * u
    for i, r in enumerate(s["rows"]):
        p += row(cx, cw, yy + i * 33 * u, u, sc, *r)
    return p + nav(sx, sy, sw, sh, sc, u, a)


def screen_dash(sx, sy, sw, sh, sc, a, s):
    u = sw / 200; cx = sx + 12 * u; cw = sw - 24 * u; yy = sy + 26 * u
    p = [f'<text x="{cx}" y="{yy+8*u}" font-family="{FONT}" font-size="{7*u}" fill="{sc["smuted"]}">{escape(s["hi"])}</text>',
         f'<text x="{cx}" y="{yy+21*u}" font-family="{FONT}" font-size="{12*u}" font-weight="800" fill="{sc["stext"]}">{escape(s["title"])}</text>',
         f'<circle cx="{sx+sw-22*u}" cy="{yy+13*u}" r="{9*u}" fill="{a["acc"][1]}" fill-opacity=".2"/>']
    yy += 32 * u; hh = 78 * u
    p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{hh}" rx="{12*u}" fill="url(#hero)"/>',
          f'<text x="{cx+11*u}" y="{yy+17*u}" font-family="{FONT}" font-size="{7*u}" fill="#fff" fill-opacity=".85">{escape(s["lab"])}</text>',
          f'<text x="{cx+11*u}" y="{yy+35*u}" font-family="{FONT}" font-size="{15*u}" font-weight="800" fill="#fff">{escape(s["val"])}</text>',
          f'<text x="{cx+11*u}" y="{yy+47*u}" font-family="{FONT}" font-size="{6.2*u}" fill="#fff" fill-opacity=".9">{escape(s["sub"])}</text>',
          f'<path class="line" d="M{cx+11*u} {yy+68*u} L{cx+40*u} {yy+60*u} L{cx+66*u} {yy+64*u} L{cx+96*u} {yy+54*u} L{cx+122*u} {yy+58*u} L{cx+cw-11*u} {yy+46*u}" '
          f'fill="none" stroke="#fff" stroke-width="{2*u}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>']
    yy += hh + 12 * u
    if s.get("tiles"):
        tw = (cw - 3 * 6 * u) / 4
        for i, tl in enumerate(s["tiles"]):
            tx = cx + i * (tw + 6 * u)
            p += [f'<rect x="{tx}" y="{yy}" width="{tw}" height="{38*u}" rx="{9*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
                  f'<rect x="{tx+tw/2-8*u}" y="{yy+6*u}" width="{16*u}" height="{16*u}" rx="{5*u}" fill="{a["acc"][1]}" fill-opacity=".2"/>',
                  f'<circle cx="{tx+tw/2}" cy="{yy+14*u}" r="{3*u}" fill="{a["acc"][1]}"/>',
                  f'<text x="{tx+tw/2}" y="{yy+32*u}" text-anchor="middle" font-family="{FONT}" font-size="{5.6*u}" font-weight="700" fill="{sc["stext"]}">{escape(tl)}</text>']
        yy += 46 * u
    else:
        p.append(f'<text x="{cx}" y="{yy+4*u}" font-family="{FONT}" font-size="{8*u}" font-weight="700" fill="{sc["stext"]}">Watchlist</text>')
        yy += 10 * u
    for i, (nm, val, col) in enumerate(s["rows"]):
        p += row(cx, cw, yy + i * 30 * u, u, sc, nm, "", val, col, a["acc"][1], h=25)
    return p + nav(sx, sy, sw, sh, sc, u, a)


def phone(t, x, y, w, dark, a, spec):
    sc = THEMES["dark" if dark else "light"]
    h, r, pad = w * 2.05, w * .14, w * .045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    u = sw / 200
    body = (screen_dash if spec[0] == "dash" else screen_list)(sx, sy, sw, sh, sc, a, spec[1])
    cid = f"ph{int(x)}"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["phone"]}" filter="url(#shadow)"/>'
            f'<clipPath id="{cid}"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r-pad}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{sc["screen"]}"/>' + "".join(body) + '</g>'
            f'<rect x="{sx+sw/2-18*u}" y="{sy+6*u}" width="{36*u}" height="{8*u}" rx="{4*u}" fill="{t["phone"]}"/>')


LOGOS = {
    "wallet": '<rect x="-19" y="-13" width="38" height="26" rx="6"/><path d="M8 -3 H19 V6 H8 A4.5 4.5 0 0 1 8 -3Z"/>',
    "chart": '<path d="M-18 14 L-6 0 L4 8 L18 -14"/><path d="M8 -14 H18 V-4"/>',
    "pyramid": '<path d="M-20 14 L0 -16 L20 14 Z"/><path d="M-9 14 L0 0 L9 14"/>',
    "book": '<path d="M-19 -13 H-3 Q0 -13 0 -9 V15 Q0 11 -3 11 H-19 Z"/><path d="M19 -13 H3 Q0 -13 0 -9 V15 Q0 11 3 11 H19 Z"/>',
    "food": '<circle r="16"/><path d="M-5 -8 V8 M5 -8 V8 M-5 0 H5"/>',
}


def banner(t, a):
    W, H = 1200, 560
    chip_svg, xx, cy = [], 64, 462
    for c in a["stack"]:
        w = len(c) * 8.4 + 26
        if xx + w > 650:
            xx, cy = 64, cy + 40
        chip_svg.append(f'<rect x="{xx}" y="{cy}" width="{w}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                        f'<text x="{xx+w/2}" y="{cy+20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{t["text"]}">{escape(c)}</text>')
        xx += w + 8
    feat_svg = []
    for i, (title, d) in enumerate(a["feats"]):
        fy, col = 284 + i * 56, a["fc"][i]
        feat_svg.append(f'<g class="fadein" style="animation-delay:{.2+i*.15}s"><rect x="64" y="{fy}" width="40" height="40" rx="12" fill="{col}" fill-opacity=".16"/>'
                        f'<circle cx="84" cy="{fy+20}" r="7" fill="{col}"/>'
                        f'<text x="120" y="{fy+17}" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["text"]}">{escape(title)}</text>'
                        f'<text x="120" y="{fy+38}" font-family="{FONT}" font-size="15" fill="{t["muted"]}">{escape(d)}</text></g>')
    ar = (f'<text x="646" y="152" text-anchor="end" font-family="{ARFONT}" font-size="50" font-weight="700" fill="{a["acc"][0]}">{a["ar"]}</text>' if a["ar"] else "")
    name_sz = 48 if len(a["name"]) < 10 else 44
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">{escape(a['name'])} — featured project</title>
<desc id="d">{escape(a['name'])}: {escape(a['tag'])} {escape(' '.join(a['desc']))}</desc>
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
{defs(t, a)}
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
  <g transform="translate(102 142)" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{LOGOS[a['logo']]}</g>
  <text x="160" y="152" font-family="{FONT}" font-size="{name_sz}" font-weight="800" fill="{t['text']}" letter-spacing="-1">{escape(a['name'])}</text>
  {ar}
  <text x="162" y="178" font-family="{FONT}" font-size="17" font-weight="600" fill="{a['acc'][1]}">{escape(a['tag'])}</text>
  <text x="64" y="224" font-family="{FONT}" font-size="17" fill="{t['muted']}">{escape(a['desc'][0])}</text>
  <text x="64" y="246" font-family="{FONT}" font-size="17" fill="{t['muted']}">{escape(a['desc'][1])}</text>
</g>
{''.join(feat_svg)}
{''.join(chip_svg)}
<g class="float">{phone(t, 745, 40, 225, t is THEMES['dark'], a, a['screens'][0])}</g>
<g class="float2">{phone(t, 925, 86, 225, t is not THEMES['dark'], a, a['screens'][1])}</g>
</svg>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for a in APPS:
        for mode, t in THEMES.items():
            with open(os.path.join(OUT, f"{a['slug']}-{mode}.svg"), "w", encoding="utf-8") as f:
                f.write(banner(t, a))
    print("ok", sorted(os.listdir(OUT)))
