"""Writes the HTML for ../prices_2027.pdf from the same rows as ../prices_2027.csv. Usage: python3 price_pdf.py out.html"""
import html, sys
from price_build import rows, conv, PER_GBP, FX_URL, NIGHTS
from price_text import text
R = rows(); e = html.escape; P = ("P1", "P2", "P3")
TITLE = {"P1": ("Easter", "22 March – 2 April 2027"), "P2": ("Late April", "18 – 29 April 2027"), "P3": ("Late May", "19 – 30 May 2027")}
REG = {"Gulf & Middle East": "Gulf and Jordan", "Egypt": "Egypt", "East & Southern Africa": "East and southern Africa", "Indian Ocean islands": "Mauritius", "South Asia": "India and Nepal", "Eastern Mediterranean": "Greece, Cyprus, Turkey and Italy", "North-west Africa & Atlantic": "Spain, Portugal and Tunisia", "Central Asia & Caucasus": "Armenia and Uzbekistan", "East Asia": "China"}
regs = list(REG); assert {x["r"]["region"] for x in R} == set(REG)
near = lambda x, n: int(x / n + 0.5) * n
m = lambda x, s, n=10: f"{s}{near(x, n):,}"
MARK = {"month": "", "odd": "†", "year": "‡", "join": "§", "wide": "¶"}
a = lambda u, t, c="": f'<a href="{e(u)}"{f" class={c}" if c else ""}>{t}</a>'
def fcell(F, s):
    if F["amount"] is None: return "<td>no data</td>"
    return f'<td>{a(F["urls"][0], m(F["amount"], s))}<sup>{a(F["urls"][1], MARK[F["kind"]]) if len(F["urls"]) > 1 else MARK[F["kind"]]}</sup></td>'
def rule(x):
    o = []
    for n, s in (("London", x["sL"]), ("Melbourne", x["sM"])):
        if s[0] == "yes": continue
        o.append(f"{n}: slower route" if s[0].startswith("yes") else f"{n}: none found")
    return f'<td class="nw {"bad" if any("none" in y for y in o) else "mid" if o else ""}">{"; ".join(o) or "Yes, both"}</td>'
def table(p):
    out = []; n = 0
    for g in regs:
        L = sorted((x for x in R if x["p"] == p and x["r"]["region"] == g), key=lambda x: x["r"]["destination"])
        if not L: continue
        out.append(f'<tbody><tr class="g"><th colspan="8">{e(REG[g])}</th></tr>')
        for x in L:
            n += 1; H = x["H"]; r = x["r"]
            tag = '<span class="tag">Waiting on the rain rule</span>' if r["pending"] else ""
            meal = " with meals" if H["dated"] else ""
            out.append(f'<tr><td class="pl"><b>{e(r["destination"])}</b>{tag}</td>{fcell(x["L"], "£")}{fcell(x["M"], "A$")}<td>{m(conv(H["usd"], "USD", "AUD"), "A$", 5)} <span class="q">/ {m(conv(H["usd"], "USD", "GBP"), "£", 5)}{meal}</span>{"" if H["grade"] == "fair" else f'<span class="gr">{H["grade"]}</span>'}</td><td class="tot">{"no total" if x["aud"] is None else m(x["aud"], "A$", 100)}</td><td class="tot">{"no total" if x["gbp"] is None else m(x["gbp"], "£", 50)}</td>{rule(x)}<td class="nw">{a(x["iL"], "London")} · {a(x["iM"], "Melbourne")}</td></tr>')
        out.append("</tbody>")
    return "".join(out), n
HEAD = '<colgroup><col style="width:27%"><col style="width:7.5%"><col style="width:8.5%"><col style="width:16.5%"><col style="width:6.5%"><col style="width:6.5%"><col style="width:14%"><col style="width:13.5%"></colgroup><thead><tr><th>Place</th><th>London return, one person</th><th>Melbourne return, one person</th><th>Hotel room, per night</th><th>Total for two, A$</th><th>Total for two, £</th><th>3-hour stopover rule (outbound)</th><th>Open a live ITA search</th></tr></thead>'
T = {p: table(p) for p in P}; assert sum(T[p][1] for p in P) == 96
sec = "".join(f'<section class="{"pb" if p == "P1" else "w"}"><h2>{TITLE[p][0]}<span>{TITLE[p][1]}, {NIGHTS} nights</span></h2><table class="t">{HEAD}{T[p][0]}</table></section>' for p in P)
# hotels appendix: one row per place, quoted prices
seen = {}; order = []
for x in R:
    if x["id"] not in seen: order.append(x["id"])
    seen.setdefault(x["id"], []).append(x)
def hrow(i):
    X = seen[i]; H = X[0]["H"]; W = {"P1": "Easter", "P2": "Apr", "P3": "May"}
    if H["dated"]: q = "; ".join(f'{a(h["url"], e(h["name"]))} ({e(h["note"])}): ' + ", ".join(f'{W[x["p"]]} US${round(x["H"]["list"][k]["usd"])}' for x in X) for k, h in enumerate(H["list"]))
    else: q = "; ".join(f'{a(h["url"], e(h["name"]))}{f" {h["stars"]}★" if h["stars"] else " (no star rating shown)"} US${round(h["usd"])}' for h in H["list"])
    adj = "2027 rates, no change needed" if H["dated"] else "none: no monthly figures" if H["fac"] is None else ", ".join(f'{W[x["p"]]} ×{x["H"]["fac"]:.2f}{"*" if x["H"]["raw"] != x["H"]["fac"] else ""}' for x in X)
    return f'<tr><td><b>{e(X[0]["r"]["destination"])}</b></td><td>{q}{f"<br><i>{e(H["note"][0].upper() + H["note"][1:])}.</i>" if H["note"] else ""}</td><td>{adj}</td><td>{X[0]["H"]["grade"].capitalize() if len({x["H"]["grade"] for x in X}) == 1 else ", ".join(f"{W[x["p"]]} {x["H"]["grade"]}" for x in X)}</td></tr>'
hot = '<table class="t h"><colgroup><col style="width:21%"><col style="width:55%"><col style="width:15%"><col style="width:9%"></colgroup><thead><tr><th>Place</th><th>Hotels and prices as shown</th><th>My seasonal change</th><th>Confidence</th></tr></thead><tbody>' + "".join(hrow(i) for i in sorted(order, key=lambda i: seen[i][0]["r"]["destination"])) + "</tbody></table>"
ex = "".join(f'<tr><td><b>{e(seen[i][0]["r"]["destination"])}</b></td><td>{side}</td><td>{e(s[0][0].upper() + s[0][1:])}</td><td>{e(s[1][0].upper() + s[1][1:])}</td></tr>' for i in order for side, s in (("London", seen[i][0]["sL"]), ("Melbourne", seen[i][0]["sM"])) if s[0] != "yes")
X = text(R, seen)
CSS = """
@page{size:A4 landscape;margin:11mm 12mm 13mm}*{box-sizing:border-box}
body{font:10.3pt/1.34 Carlito,sans-serif;color:#22302f;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font:700 24pt/1.1 Carlito;margin:0 0 2mm;color:#12403d}h2{font:700 16pt/1.2 Carlito;margin:0 0 2mm;color:#12403d;break-after:avoid}h2 span{font:400 11.5pt Carlito;color:#5d6d6b;margin-left:3mm}
h3{font:700 11.5pt/1.3 Carlito;margin:3mm 0 1mm;color:#12403d;break-after:avoid}p{margin:0 0 2.2mm;max-width:260mm}.sub{font-size:12pt;color:#4a5b59;margin-bottom:3mm}
ul{margin:0 0 2mm;padding-left:5mm;max-width:225mm}li{margin-bottom:1.1mm}a{color:#0c5f8a;text-decoration:none}
.pb{break-before:page}.w{margin-top:8mm}
table{border-collapse:collapse;width:100%}.t{table-layout:fixed}.t th,.t td{text-align:left;vertical-align:top;padding:.95mm 1.5mm;font-size:9.8pt;line-height:1.27}
.t thead th{font-size:9pt;color:#5d6d6b;font-weight:600;border-bottom:1pt solid #9fb0ad;vertical-align:bottom}.t td{border-bottom:.5pt solid #dfe5e3}.t tr{break-inside:avoid}
.t .g th{background:#e9f1ef;color:#12403d;font-size:10.5pt;font-weight:700;padding:.9mm 1.5mm}.t .g{break-after:avoid}
.pl b{font-size:10pt}.q{color:#4a5b59}.gr{color:#7a4b00;font-size:9pt;margin-left:1.5mm}.tot{font-weight:700}.nw{white-space:nowrap}.bad{color:#9a2b16}.mid{color:#7a4b00}sup{line-height:0;font-size:8pt}
.tag{display:inline-block;background:#fbe6b8;color:#5c4200;border-radius:2pt;font-size:8.8pt;line-height:1.2;padding:.2mm 1.4mm;margin-left:1.5mm}
.key{background:#f4f7f6;padding:2.5mm 4mm 1.5mm;margin:0 0 3mm;break-inside:avoid}.key h3{margin-top:0}.h i{font-style:normal;color:#5d6d6b}.two{display:grid;grid-template-columns:1fr 1fr;gap:0 9mm}.two ul{margin-bottom:0}.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 8mm}
"""
DOC = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Holiday prices for 2027</title><style>{CSS}</style></head><body>
<h1>What the 2027 holidays might cost</h1><p class="sub">Indicative flight and hotel prices for two people, one flying from London and one from Melbourne, on the 96 place-and-date options still on the list.</p>
{X["top"]}{sec}
<section class="pb"><h2>Stopovers longer than 3 hours</h2>{X["stops"]}<table class="t"><colgroup><col style="width:25%"><col style="width:10%"><col style="width:22%"><col style="width:43%"></colgroup><thead><tr><th>Place</th><th>From</th><th>Trip with every wait 3 hours or less?</th><th>Route found</th></tr></thead><tbody>{ex}</tbody></table></section>
<section class="w">{X["odd"]}</section>
<section class="pb">{X["trust"]}</section>
<section class="w"><h2>Hotels used</h2>{X["hot"]}{hot}</section>
</body></html>"""
open(sys.argv[1], "w").write(DOC.replace("Page {odd} explains", f"Page {sys.argv[2]} explains" if len(sys.argv) > 2 else "The section on trust explains"))
print({p: T[p][1] for p in P}, "rows; fares", {k: sum(x[s]["kind"] == k for x in R for s in "LM" if x[s]["amount"]) for k in MARK})
