import json
import math
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "profile"
DATA = json.loads((ROOT / "data" / "stats.json").read_text())
BASE = json.loads((ROOT / "profile.json").read_text())
P = BASE
LANG = "pt"

L10N = {
    "pt": {
        "online": "online", "data": "dados", "home": "casa", "focus": "foco", "focus_val": "'apps de ponta a ponta'",
        "langs": "LINGUAGENS MAIS USADAS", "public": "repositórios públicos", "contrib": "CONTRIBUIÇÕES NO ÚLTIMO ANO",
        "contribs": "contribuições", "less": "menos", "more": "mais", "days": ["seg", "qua", "sex"],
        "months": ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"],
        "year": "contribuições no ano", "commits": "commits", "prs": "pull requests", "repos": "repositórios públicos",
        "streak": "maior sequência (dias)", "active": "dias ativos", "best": "maior sequência", "avg": "média por dia ativo",
        "dias": "dias", "height": "altura = contribuições do dia", "thanks": "· obrigado pela visita", "trajectory": "Trajetória",
        "about_title": "Sobre", "dec": ",",
        "sections": [("whoami", "SOBRE", "about"), ("cat trajetoria.log", "TRAJETÓRIA", "trajetoria"),
                     ("ls projetos/ --destaque", "PROJETOS", "projects"), ("git status --em-andamento", "EM CONSTRUÇÃO", "building"),
                     ("flutter doctor --stack", "TECNOLOGIAS", "stack"), ("git log --stat --all", "ATIVIDADE", "stats"),
                     ("./contato.sh", "CONTATO", "contact")],
    },
    "en": {
        "online": "online", "data": "data", "home": "home", "focus": "focus", "focus_val": "'apps end to end'",
        "langs": "MOST USED LANGUAGES", "public": "public repositories", "contrib": "CONTRIBUTIONS IN THE LAST YEAR",
        "contribs": "contributions", "less": "less", "more": "more", "days": ["mon", "wed", "fri"],
        "months": ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"],
        "year": "contributions this year", "commits": "commits", "prs": "pull requests", "repos": "public repositories",
        "streak": "longest streak (days)", "active": "active days", "best": "longest streak", "avg": "average per active day",
        "dias": "days", "height": "height = contributions that day", "thanks": "· thanks for stopping by", "trajectory": "Experience",
        "about_title": "About", "dec": ".",
        "sections": [("whoami", "ABOUT", "about"), ("cat experience.log", "EXPERIENCE", "trajetoria"),
                     ("ls projects/ --featured", "PROJECTS", "projects"), ("git status --in-progress", "IN PROGRESS", "building"),
                     ("flutter doctor --stack", "STACK", "stack"), ("git log --stat --all", "ACTIVITY", "stats"),
                     ("./contact.sh", "CONTACT", "contact")],
    },
}
L = L10N["pt"]

BG = "#0a0d12"
PANEL = "#0f141b"
PANEL2 = "#131a24"
BORDER = "#1f2a37"
TEXT = "#e6edf3"
MUTED = "#7d8796"
DIM = "#4b5563"
BLUE = "#54c5f8"
BLUE2 = "#0175c2"
TEAL = "#2dd4bf"
GREEN = "#4ade80"
GOLD = "#fbbf24"
PINK = "#f472b6"
ACCENTS = {"blue": BLUE, "teal": TEAL, "gold": GOLD, "pink": PINK}
LEVELS = ["#161d27", "#0b3a5c", "#0f5f94", "#1e8fd0", "#7fd6ff"]

SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,monospace"
W = 880


def esc(s) -> str:
    return escape(str(s), quote=True)


def t(x, y, s, size=14, fill=TEXT, font=SANS, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def svg(w, h, body, title="", style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n'
            f"<title>{esc(title)}</title>\n<style>{style}</style>\n{body}\n</svg>\n")


def save(name, content):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")


def wrap(s, width_px, size):
    limit = max(10, int(width_px / (size * 0.52)))
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > limit:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


def fmt(n):
    return f"{n:,}".replace(",", ".")


def panel(w, h, fill=PANEL, rx=14):
    return f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="{fill}" stroke="{BORDER}"/>'


FADE = ".f{opacity:0;animation:f .6s ease forwards}@keyframes f{to{opacity:1}}"
BLINK = ".c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}"


def header():
    code = [
        [("class ", PINK), ("Davi ", BLUE), ("extends ", PINK), ("Dev", TEAL), (" {", TEXT)],
        [("  final ", PINK), ("stack", TEXT), (" = [", TEXT), ("'Flutter'", GREEN), (", ", TEXT), ("'Dart'", GREEN), ("];", TEXT)],
        [("  final ", PINK), (L["data"], TEXT), (" = [", TEXT), ("'Firebase'", GREEN), (", ", TEXT), ("'Supabase'", GREEN), ("];", TEXT)],
        [("  final ", PINK), (L["home"], TEXT), (" = ", TEXT), ("'Asimov Jr.'", GREEN), (";", TEXT)],
        [("", TEXT)],
        [("  @override", GOLD)],
        [("  String ", TEAL), ("get ", PINK), (L["focus"], BLUE), (" => ", TEXT), (L["focus_val"], GREEN), (";", TEXT)],
        [("}", TEXT)],
    ]
    ex, ey, ew, eh = 470, 40, 384, 200
    lines = []
    for i, parts in enumerate(code):
        y = ey + 56 + i * 18
        spans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in parts)
        lines.append(t(ex + 18, y, i + 1, 11, DIM, MONO, anchor="end"))
        lines.append(
            f'<clipPath id="l{i}"><rect x="{ex + 26}" y="{y - 12}" height="16" width="0">'
            f'<animate attributeName="width" from="0" to="{ew - 30}" begin="{0.5 + i * 0.35:.2f}s" dur=".5s" fill="freeze"/></rect></clipPath>'
            f'<text x="{ex + 30}" y="{y}" xml:space="preserve" font-family="{MONO}" font-size="11.5" clip-path="url(#l{i})">{spans}</text>'
        )
    tags = "  ·  ".join(P["tags"])
    body = f"""
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#07233a"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="#062a2a"/></linearGradient>
  <pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#fff" stroke-opacity=".035"/></pattern>
  <clipPath id="sub"><rect x="36" y="150" height="20" width="0"><animate attributeName="width" from="0" to="420" begin=".2s" dur="1.4s" fill="freeze"/></rect></clipPath>
</defs>
<rect width="{W}" height="270" rx="14" fill="url(#bg)"/>
<rect width="{W}" height="270" rx="14" fill="url(#g)"/>
<circle cx="40" cy="32" r="4" fill="{GREEN}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
{t(52, 36, f"~/tasedavi-droid · {L['online']} · {P['location']}", 11, MUTED, MONO)}
{t(36, 128, P["name"], 54, TEXT, SANS, 800)}
<g clip-path="url(#sub)">{t(36, 165, P["subtitle"], 11, BLUE, MONO, 600, extra='letter-spacing="1.5"')}</g>
{t(36, 196, "›", 16, TEAL, MONO, 700)}<rect class="c" x="52" y="184" width="9" height="15" fill="{BLUE}"/>
{t(36, 236, tags, 10, MUTED, MONO, extra='letter-spacing="2"')}
<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="10" fill="#0b1118" stroke="{BORDER}"/>
<path d="M{ex} {ey + 28}H{ex + ew}" stroke="{BORDER}"/>
<circle cx="{ex + 16}" cy="{ey + 14}" r="5" fill="#ff5f57"/><circle cx="{ex + 32}" cy="{ey + 14}" r="5" fill="#febc2e"/><circle cx="{ex + 48}" cy="{ey + 14}" r="5" fill="#28c840"/>
{t(ex + ew / 2, ey + 18, "davi.dart", 11, MUTED, MONO, anchor="middle")}
{"".join(lines)}
"""
    save("header.svg", svg(W, 270, body, P["subtitle"], BLINK))


def title(n, cmd, label):
    prompt = P["user"] + "@github"
    cx = 48 + (len(prompt) + 4) * 7.8
    cw = len(cmd) * 7.8 + 6
    body = f"""
{panel(W, 44, PANEL, 8)}
<rect x="0" y="0" width="4" height="44" rx="2" fill="{BLUE}"/>
{t(20, 27, f"{n:02d}", 12, BLUE, MONO, 700)}
<clipPath id="cmd"><rect x="0" y="10" height="24" width="{cx}"><animate attributeName="width" from="{cx}" to="{cx + cw}" dur="1.1s" fill="freeze"/></rect></clipPath>
<text x="48" y="27" font-family="{MONO}" font-size="13" xml:space="preserve" clip-path="url(#cmd)"><tspan fill="{GREEN}">{esc(prompt)}</tspan><tspan fill="{MUTED}">:~$ </tspan><tspan fill="{TEXT}">{esc(cmd)}</tspan></text>
<rect class="c" x="{cx + cw + 4}" y="16" width="8" height="15" fill="{BLUE}"/>
{t(W - 20, 27, label, 10, MUTED, MONO, anchor="end", extra='letter-spacing="2"')}
"""
    return svg(W, 44, body, f"{n:02d} / {label.title()}", BLINK)


def about():
    lines = wrap(P["about"], 500, 15)
    h = max(60 + len(lines) * 24, 60 + len(P["about_facts"]) * 40) + 20
    txt = "".join(t(32, 52 + i * 24, l, 15, TEXT) for i, l in enumerate(lines))
    facts = "".join(
        f'<g class="f" style="animation-delay:{i * .15}s">{t(600, 50 + i * 40, k.upper(), 10, BLUE, MONO, 600, extra='letter-spacing="2"')}'
        f'{t(600, 68 + i * 40, v, 13, MUTED)}</g>'
        for i, (k, v) in enumerate(P["about_facts"])
    )
    body = f"""{panel(W, h)}
<path d="M14 26V14H26M{W - 26} 14H{W - 14}V26M14 {h - 26}V{h - 14}H26M{W - 26} {h - 14}H{W - 14}V{h - 26}" fill="none" stroke="{DIM}"/>
<path d="M572 34V{h - 34}" stroke="{BORDER}"/>
{txt}{facts}"""
    save("about-card.svg", svg(W, h, body, P["about"], FADE))


def trajetoria():
    items = P["timeline"]
    h = 40 + len(items) * 84
    rows = []
    for i, (when, role, org, desc) in enumerate(items):
        y = 44 + i * 84
        color = [BLUE, TEAL, GOLD, PINK][i % 4]
        rows.append(
            f'<g class="f" style="animation-delay:{i * .2}s">'
            f'<circle cx="40" cy="{y}" r="7" fill="{PANEL}" stroke="{color}" stroke-width="2"/>'
            f'{t(64, y + 5, role, 16, TEXT, SANS, 700)}'
            f'{t(W - 32, y + 5, when, 11, MUTED, MONO, anchor="end")}'
            f'{t(64, y + 26, org, 12, color, MONO, 600)}'
            f'{t(64, y + 48, desc, 13, MUTED)}</g>'
        )
    body = f'{panel(W, h)}<path d="M40 44V{44 + (len(items) - 1) * 84}" stroke="{BORDER}" stroke-width="2"/>{"".join(rows)}'
    save("trajetoria.svg", svg(W, h, body, L["trajectory"], FADE))


def project(p):
    w, h = 436, 250
    c = ACCENTS[p["accent"]]
    lines = wrap(p["desc"], w - 60, 15)[:3]
    desc = "".join(t(26, 122 + i * 22, l, 15, MUTED) for i, l in enumerate(lines))
    x = 26
    pills = []
    for tag in p["tags"]:
        pw = len(tag) * 7.6 + 26
        pills.append(f'<rect x="{x}" y="{h - 52}" width="{pw:.0f}" height="28" rx="14" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-opacity=".45"/>'
                     + t(x + pw / 2, h - 33, tag, 12, c, MONO, 500, "middle"))
        x += pw + 8
    bw = len(p["badge"]) * 7.4 + 34
    badge_color = GREEN if p.get("url") else c
    body = f"""
<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}" stop-opacity=".12"/><stop offset=".6" stop-color="{PANEL}" stop-opacity="0"/></linearGradient></defs>
{panel(w, h)}<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="url(#pg)"/>
{t(26, 44, p["category"], 10, c, MONO, 600, extra='letter-spacing="1.6"')}
{t(26, 90, p["name"], 30, TEXT, SANS, 800)}
<rect x="{w - 26 - bw}" y="24" width="{bw}" height="26" rx="13" fill="{badge_color}" fill-opacity=".1" stroke="{badge_color}" stroke-opacity=".6"/>
<circle cx="{w - 26 - bw + 14}" cy="37" r="4" fill="{badge_color}"/>
{t(w - 26 - bw + 24, 41, p["badge"], 10, badge_color, MONO, 700, extra='letter-spacing="1"')}
{desc}{"".join(pills)}"""
    save(f"project-{p['id']}.svg", svg(w, h, body, f"{p['name']}: {p['desc']}"))


def streaks(cal):
    best = cur = 0
    for d in cal:
        cur = cur + 1 if d["count"] else 0
        best = max(best, cur)
    days = cal[:-1] if cal and not cal[-1]["count"] else cal
    current = 0
    for d in reversed(days):
        if not d["count"]:
            break
        current += 1
    return current, best


def stats():
    cal = DATA["calendar"]
    current, best = streaks(cal)
    active = sum(1 for d in cal if d["count"])
    items = [
        (fmt(DATA["total_contributions"]), L["year"], BLUE),
        (fmt(DATA["commits"]), L["commits"], TEAL),
        (fmt(DATA["prs"]), L["prs"], GOLD),
        (fmt(DATA["public_repos"]), L["repos"], PINK),
        (f"{best}", L["streak"], GREEN),
    ]
    cells = []
    cw = (W - 40) / len(items)
    for i, (v, label, c) in enumerate(items):
        x = 20 + i * cw
        cells.append(f'<g class="f" style="animation-delay:{i * .12}s"><rect x="{x + 12}" y="26" width="22" height="3" rx="1.5" fill="{c}"/>'
                     f'{t(x + 12, 66, v, 28, TEXT, SANS, 800)}{t(x + 12, 88, label, 11, MUTED, MONO)}</g>')
    body = f'{panel(W, 116)}{"".join(cells)}'
    save("stats.svg", svg(W, 116, body, "GitHub stats", FADE))


def langs():
    items = sorted(DATA["languages"].items(), key=lambda kv: -kv[1]["size"])[:6]
    total = sum(v["size"] for _, v in items) or 1
    x, bar = 24.0, []
    for name, info in items:
        w = (W - 48) * info["size"] / total
        bar.append(f'<rect x="{x:.1f}" y="52" width="{w:.1f}" height="8" fill="{info["color"] or MUTED}"/>')
        x += w
    legend = []
    for i, (name, info) in enumerate(items):
        lx, ly = 24 + (i % 3) * 284, 92 + (i // 3) * 26
        legend.append(f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{info["color"] or MUTED}"/>{t(lx + 18, ly, name, 13, TEXT, SANS, 600)}'
                      f'{t(lx + 250, ly, f"{100 * info["size"] / total:.1f}%", 11, MUTED, MONO, anchor="end")}')
    h = 92 + ((len(items) + 2) // 3) * 26
    body = (f'{panel(W, h)}{t(24, 34, L["langs"], 10, BLUE, MONO, 600, extra='letter-spacing="2"')}'
            f'{t(W - 24, 34, L["public"], 10, MUTED, MONO, anchor="end")}'
            f'<clipPath id="r"><rect x="24" y="52" width="{W - 48}" height="8" rx="4"/></clipPath><g clip-path="url(#r)">{"".join(bar)}</g>{"".join(legend)}')
    save("langs.svg", svg(W, h, body, L["langs"].capitalize()))


def level(c, peak):
    return 0 if c == 0 else min(4, 1 + int(3.999 * c / peak))


def weeks():
    cal = DATA["calendar"][-371:]
    off = (date.fromisoformat(cal[0]["date"]).weekday() + 1) % 7
    return [(divmod(i + off, 7), d) for i, d in enumerate(cal)], max((d["count"] for d in cal), default=1) or 1




def heatmap():
    cells, peak = weeks()
    s, g, ox, oy = 12, 3, 58, 70
    rects, months, seen = [], [], set()
    for (wk, dow), d in cells:
        x, y = ox + wk * (s + g) - 4, oy + dow * (s + g)
        rects.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2.5" fill="{LEVELS[level(d["count"], peak)]}"><title>{d["date"]}: {d["count"]}</title></rect>')
        m = d["date"][:7]
        if dow == 0 and m not in seen and int(d["date"][8:]) <= 7:
            seen.add(m)
            months.append(t(x, oy - 10, L["months"][int(m[5:]) - 1], 10, MUTED, MONO))
    labels = "".join(t(24, oy + r * (s + g) + 10, n, 10, MUTED, MONO) for r, n in zip([1, 3, 5], L["days"]))
    leg = "".join(f'<rect x="{W - 150 + i * 16}" y="{oy + 7 * (s + g) + 10}" width="12" height="12" rx="2" fill="{c}"/>' for i, c in enumerate(LEVELS))
    h = oy + 7 * (s + g) + 36
    body = (f'{panel(W, h)}{t(24, 34, L["contrib"], 10, BLUE, MONO, 600, extra='letter-spacing="2"')}'
            f'{t(W - 24, 34, f"{fmt(DATA["total_contributions"])} {L["contribs"]}", 11, TEXT, MONO, 600, "end")}'
            f'{"".join(months)}{labels}{"".join(rects)}'
            f'{t(W - 158, oy + 7 * (s + g) + 20, L["less"], 10, MUTED, MONO, anchor="end")}{leg}{t(W - 64, oy + 7 * (s + g) + 20, L["more"], 10, MUTED, MONO)}')
    save("heatmap.svg", svg(W, h, body, L["contrib"].capitalize()))


def heatmap3d():
    cells, peak = weeks()
    ux, uy, vx, vy = 12.2, -2.1, 6.8, 6.0
    ox, oy, k = 60, 285, 0.86
    polys = []
    for (wk, dow), d in sorted(cells, key=lambda c: (-c[0][0], c[0][1])):
        hgt = 3 if not d["count"] else 6 + 70 * math.sqrt(d["count"] / peak)
        col = LEVELS[level(d["count"], peak)]
        px, py = ox + wk * ux + dow * vx, oy + wk * uy + dow * vy
        a, b = (px, py), (px + ux * k, py + uy * k)
        c, e = (b[0] + vx * k, b[1] + vy * k), (px + vx * k, py + vy * k)

        def pts(*ps, up=0):
            return " ".join(f"{x:.1f},{y - up:.1f}" for x, y in ps)

        def shade(hexc, f):
            return "#" + "".join(f"{int(int(hexc[i:i + 2], 16) * f):02x}" for i in (1, 3, 5))

        left = f"{pts(a, e, up=hgt)} {pts(e, a)}"
        front = f"{pts(e, c, up=hgt)} {pts(c, e)}"
        polys.append(f'<g class="col" style="animation-delay:{(52 - wk) * .018:.2f}s"><title>{d["date"]}: {d["count"]}</title>'
                     f'<polygon points="{left}" fill="{shade(col, .6)}"/><polygon points="{front}" fill="{shade(col, .8)}"/>'
                     f'<polygon points="{pts(a, b, c, e, up=hgt)}" fill="{col}"/></g>')
    cal = DATA["calendar"]
    _, best = streaks(cal)
    active = sum(1 for d in cal if d["count"])
    avg = DATA["total_contributions"] / active if active else 0
    kpis = [(f"{active}", L["active"], BLUE), (f"{best} {L['dias']}", L["best"], TEAL), (f"{avg:.1f}".replace(".", L["dec"]), L["avg"], GOLD)]
    k_nodes = "".join(f'<rect x="{24 + i * 130}" y="56" width="20" height="3" fill="{c}"/>{t(24 + i * 130, 88, v, 22, TEXT, SANS, 800)}{t(24 + i * 130, 106, l, 10, MUTED, MONO)}'
                      for i, (v, l, c) in enumerate(kpis))
    style = ".col{transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(0);animation:g .7s cubic-bezier(.2,.8,.2,1) forwards}@keyframes g{to{transform:scaleY(1)}}"
    body = (f'{panel(W, 380)}{t(24, 34, L["contrib"] + " · 3D", 10, BLUE, MONO, 600, extra='letter-spacing="2"')}'
            f'{t(W - 24, 34, f"{fmt(DATA["total_contributions"])} {L["contribs"]}", 11, TEXT, MONO, 600, "end")}{k_nodes}'
            f'{t(W - 24, 362, L["height"], 10, MUTED, MONO, anchor="end")}{"".join(polys)}')
    save("heatmap-3d.svg", svg(W, 380, body, L["contrib"].capitalize() + " 3D", style))


def footer():
    body = f"""
<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{BLUE2}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient></defs>
<rect width="{W}" height="130" rx="14" fill="{PANEL}"/>
<path fill="url(#w)" fill-opacity=".35" d="M0 80 Q220 50 440 80 T880 80 V130 H0Z"><animate attributeName="d" dur="8s" repeatCount="indefinite"
 values="M0 80 Q220 50 440 80 T880 80 V130 H0Z;M0 80 Q220 110 440 80 T880 80 V130 H0Z;M0 80 Q220 50 440 80 T880 80 V130 H0Z"/></path>
<path fill="url(#w)" fill-opacity=".6" d="M0 100 Q220 120 440 100 T880 100 V130 H0Z"><animate attributeName="d" dur="6s" repeatCount="indefinite"
 values="M0 100 Q220 120 440 100 T880 100 V130 H0Z;M0 100 Q220 80 440 100 T880 100 V130 H0Z;M0 100 Q220 120 440 100 T880 100 V130 H0Z"/></path>
{t(W / 2 - 6, 40, "✓ build passed", 11, GREEN, MONO, anchor="end")}{t(W / 2 + 6, 40, L["thanks"], 11, TEXT, MONO)}
<rect class="c" x="{W / 2 + 190}" y="29" width="7" height="14" fill="{BLUE}"/>"""
    save("footer.svg", svg(W, 130, body, L["thanks"][2:], BLINK))


def readme():
    for n, (cmd, label, key) in enumerate(L["sections"], 1):
        save(f"title-{key}.svg", title(n, cmd, label))
    name = "README.template.md" if LANG == "pt" else "README.en.template.md"
    tmpl = (ROOT / name).read_text(encoding="utf-8")
    prefix = "profile/" if LANG == "pt" else "profile/en/"

    def cards(items, link):
        rows = []
        for p in items:
            img = f'<img src="{prefix}project-{p["id"]}.svg" width="49%" alt="{esc(p["name"])}: {esc(p["desc"])}" />'
            rows.append(f'  <a href="{p["url"]}">{img}</a>' if link and p.get("url") else f"  {img}")
        return '<p align="center">\n' + "\n".join(rows) + "\n</p>"

    stack = "\n\n".join(f"◆ **{k}**<br>\n" + " ".join(f"<kbd>{esc(v)}</kbd>" for v in vs) for k, vs in P["stack"].items())
    out = (tmpl.replace("{{PROJECTS}}", cards(P["projects"], True))
               .replace("{{BUILDING}}", cards(P["building"], False))
               .replace("{{STACK}}", stack))
    (ROOT / ("README.md" if LANG == "pt" else "README.en.md")).write_text(out, encoding="utf-8")


def localized(lang):
    if lang == "pt":
        return BASE
    en = BASE["en"]
    merged = {**BASE, **{k: v for k, v in en.items() if k not in ("projects", "building")}}
    for key in ("projects", "building"):
        merged[key] = [{**p, **en[key].get(p["id"], {})} for p in BASE[key]]
    return merged


if __name__ == "__main__":
    for LANG in ("pt", "en"):
        P, L = localized(LANG), L10N[LANG]
        OUT = ROOT / "profile" if LANG == "pt" else ROOT / "profile" / "en"
        header()
        about()
        trajetoria()
        for p in P["projects"] + P["building"]:
            project(p)
        stats()
        langs()
        heatmap()
        heatmap3d()
        footer()
        readme()
