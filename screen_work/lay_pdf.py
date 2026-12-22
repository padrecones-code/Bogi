"""Writes the HTML for ../holiday_ideas_2027.pdf, a plain-language version of ../holiday_screen_2027.md.
Weather and journey figures come from ../screen_results_26h.csv. Usage: python3 lay_pdf.py out.html"""
import csv, sys, html
R = {(r["id"], r["period"][:2]): r for r in csv.DictReader(open("../screen_results_26h.csv"))}
P = ("P1", "P2", "P3"); OK = ("PASS", "BORDERLINE")
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None
rnd = lambda x: int(x + 0.5) if x >= 0 else -int(-x + 0.5)
def span(vals, unit=""):
    v = sorted({rnd(x) for x in vals if x is not None})
    return "no data" if not v else (f"{v[0]}{unit}" if len(v) == 1 else f"{v[0]}–{v[-1]}{unit}")
day = lambda r: span([f(r["station_tmax_c"])] if r["id"] == "jebelakhdar" else [f(r["tmax_c"]), f(r["station_tmax_c"])], "°")
night = lambda r: span([f(r["station_tmin_c"])] if r["id"] == "jebelakhdar" else [f(r["tmin_c"]), f(r["station_tmin_c"])], "°")
rain = lambda r: span([x * 12 / 100 for x in (f(r["wet_days_pct"]), f(r["station_wet_days_pct"])) if x is not None])
def air(r):
    d = f(r["dewpoint_at_tmax_c"]); return "Very dry" if d <= 5 else "Dry" if d <= 13 else "Slightly humid" if d <= 18 else "Humid"
def sea(r):
    s = f(r["sea_temp_c"])
    if s is None: return "–"
    s = rnd(s); return ("Warm" if s >= 24 else "Mild" if s >= 22 else "Cool") + f" {s}°"
def hrs(x):
    h = int(f(x) * 2 + 0.5) / 2; return f"{int(h)}{'½' if h % 1 else ''} h"
def stationfail(r):
    if r["round2_station_verdict"] != "FAIL": return None
    t, w = f(r["station_tmax_c"]), f(r["station_wet_days_pct"])
    return "may be too hot" if t > 36 else "may be too rainy" if w and w > 30 else "may be too cool"
def close(r):
    """plain reasons a listed place is a close call; empty list if it fits"""
    if r["round2_verdict"] not in OK: return None
    out = []
    m, l = r["melbourne_status"] == "BORDERLINE", r["london_status"] == "BORDERLINE"
    if m and l: out.append("very long trip for both")
    elif m: out.append("very long trip from Melbourne")
    elif l: out.append("long trip from London")
    s = stationfail(r)
    if s: out.append(s)
    elif r["round2_verdict"] == "BORDERLINE":
        t = f(r["station_tmax_c"]) if r["id"] == "jebelakhdar" else f(r["tmax_c"])
        if t < 26: out.append("a bit cool")
    if r["round2_verdict"] == "BORDERLINE" and f(r["wet_days_pct"]) > 25 and s != "may be too rainy": out.append("a bit rainy")
    assert out or r["round2_verdict"] == "PASS", r["id"]
    return out
def tags(r):
    o = []
    if "HIGH" in r["malaria"][:10]: o.append("Malaria tablets")
    if "DISPUTED" in r["malaria"][:14]: o.append("Malaria: ask a clinic")
    a = f(r["pct_days_aqi_max_over_150"]) or 0
    if a > 50: o.append("Poor air most days")
    elif a >= 20: o.append("Dusty or hazy some days")
    return o
G = [  # (group, [(id, name, what it is)])
 ("Oman", [("muscat","Muscat","Low-rise capital on the sea"),("nizwa","Nizwa","Old fort town below the mountains"),("wahiba","Wahiba Sands","Desert dunes and camps"),("khasab","Musandam","Fjord-like coast and boat trips"),("jebelakhdar","Jebel Akhdar","Mountain villages")]),
 ("UAE and Qatar", [("dubai","Dubai","Big modern city with beaches"),("abudhabi","Abu Dhabi","Island beaches and museums"),("rak","Ras Al Khaimah","Beaches near mountains"),("fujairah","Fujairah","Quieter beaches on the east coast"),("liwa","Liwa","Huge dunes and desert stays"),("doha","Doha, Qatar","Modern city, museums and a souk")]),
 ("Jordan", [("petra","Petra","Ancient city carved into rock"),("wadirum","Wadi Rum","Red desert, camps and jeep trips"),("deadsea_jo","The Dead Sea","The salt lake you float in"),("aqaba","Aqaba","Red Sea town with beaches and diving")]),
 ("Egypt", [("cairo","Cairo","The Pyramids and a huge, busy city"),("luxor","Luxor","Temples and tombs on the Nile"),("aswan","Aswan","Smaller Nile town with temples nearby"),("sharm","Sharm el-Sheikh","Red Sea resort known for diving"),("hurghada","Hurghada and El Gouna","Red Sea beach resorts")]),
 ("India", [("jaipur","Jaipur","Palaces, forts and markets"),("udaipur","Udaipur","Palaces beside a lake"),("jodhpur","Jodhpur","Blue old town below a huge fort"),("mountabu","Mount Abu","Small hill town with temples"),("ranthambore","Ranthambore","Tiger reserve"),("bandhavgarh","Bandhavgarh","Tiger reserve"),("kabini","Kabini","Forest and riverside wildlife lodges"),("corbett","Corbett","Wildlife park in the Himalayan foothills"),("rishikesh","Rishikesh","Yoga town on the Ganges")]),
 ("Southern Africa", [("vicfalls","Victoria Falls","The waterfall, river trips and safari"),("chobe","Chobe, Botswana","Riverside elephant safari"),("kruger","Kruger, South Africa","Classic safari"),("waterberg","Waterberg, South Africa","Safari in hilly country"),("winelands","Cape Winelands","Vineyards near Cape Town"),("durban","Durban","City beaches on the Indian Ocean"),("vilanculos","Vilanculos, Mozambique","Islands and snorkelling")]),
 ("East Africa", [("mara","Masai Mara, Kenya","Big-cat safari on open plains"),("serengeti","Serengeti, Tanzania","Safari on vast plains"),("tarangire","Tarangire, Tanzania","Safari near Ngorongoro")]),
 ("Greece and Cyprus", [("nafplio","Nafplio, Peloponnese","Old harbour town"),("heraklion","Heraklion, Crete","Ancient Knossos and beaches"),("athens","Athens Riviera","The coast just outside the city"),("mani","Kalamata and the Mani","Wild coast, stone villages"),("limassol","Limassol, Cyprus","Seaside city near mountains"),("ayianapa","Ayia Napa, Cyprus","Beaches and clear water")]),
 ("Turkey", [("antalya","Antalya","Old town, beaches and ruins"),("bodrum","Bodrum","Whitewashed harbour town and bays")]),
 ("Spain, Portugal and Tunisia", [("seville","Seville","Historic city, tapas and flamenco"),("granada","Granada","The Alhambra and mountain villages"),("alentejo","Alentejo, Portugal","Countryside and wine"),("tunis","Tunis","Old city and Roman ruins")]),
 ("Central Asia and China", [("samarkand","Samarkand, Uzbekistan","Blue-domed Silk Road city"),("yerevan","Yerevan, Armenia","Cafés and monasteries"),("beijing","Beijing","The Great Wall and imperial palaces"),("xian","Xi'an","The Terracotta Army and city walls")]),
]
listed = {i for i, p in R if R[i, p]["round2_verdict"] in OK}
assert listed == {x[0] for g in G for x in g[1]}, listed ^ {x[0] for g in G for x in g[1]}
e = html.escape
def rows(p):
    out = []; nf = nc = 0
    for g, items in G:
        L = [x for x in items if R[x[0], p]["round2_verdict"] in OK]
        if not L: continue
        shared = [x for x in tags(R[L[0][0], p]) if len(L) > 1 and all(x in tags(R[i[0], p]) for i in L)]
        note = f'<span class="tag">{e(", ".join(shared))} (all of these)</span>' if shared else ""
        out.append(f'<tbody><tr class="g"><th colspan="8">{e(g)}{note}</th></tr>')
        for i, n, d in L:
            r = R[i, p]; c = close(r); nf += not c; nc += bool(c)
            extra = (f'<span class="cc"><b>Close call:</b> {e("; ".join(c))}</span>' if c else "") + "".join(f'<span class="tag">{e(t)}</span>' for t in tags(r) if t not in shared)
            out.append(f'<tr><td class="pl"><b>{e(n)}</b><span class="d">{e(d)}</span>{"<br>" + extra if extra else ""}</td><td>{day(r)}</td><td>{night(r)}</td><td>{air(r)}</td><td>{rain(r)}</td><td>{sea(r)}</td><td>{hrs(r["london_total_h"])}</td><td>{hrs(r["melbourne_total_h"])}</td></tr>')
        out.append("</tbody>")
    return "".join(out), nf, nc
HEAD = '<colgroup><col style="width:37.4%"><col style="width:8.4%"><col style="width:8%"><col style="width:13%"><col style="width:6%"><col style="width:10%"><col style="width:7.3%"><col style="width:9.9%"></colgroup><thead><tr><th>Place</th><th>Daytime</th><th>Night</th><th>Air</th><th>Rainy days</th><th>Sea</th><th>From London</th><th>From Melbourne</th></tr></thead>'
# ---- overview grid
def why(ids, p):
    hot = cool = wet = 0
    for i in ids:
        r = R[i, p]; t, d, w = f(r["tmax_c"]), f(r["dewpoint_at_tmax_c"]), f(r["wet_days_pct"])
        if t > 36 or (t > 32 and d > 18): hot += 1
        elif d > 20 or w > 25 and t >= 26: wet += 1
        else: cool += 1
    return "Too hot" if hot >= max(cool, wet) else "Too cool" if cool >= wet else "Too rainy"
GRID = [("Oman",["muscat","nizwa","wahiba","khasab","jebelakhdar"]),("UAE and Qatar",["dubai","abudhabi","rak","fujairah","liwa","doha"]),("Jordan",["petra","wadirum","deadsea_jo","aqaba"]),("Egypt: Cairo and the Nile",["cairo","luxor","aswan"]),("Egypt: Red Sea",["sharm","hurghada"]),("Rajasthan, India",["jaipur","udaipur","jodhpur","mountabu","ranthambore"]),("Rest of India",["bandhavgarh","kabini","corbett","rishikesh"]),("Southern Africa safari",["vicfalls","chobe","kruger","waterberg"]),("Mozambique beaches",["vilanculos"]),("Cape Winelands",["winelands"]),("Kenya and Tanzania safari",["mara","serengeti","tarangire"]),("Greece and Cyprus",["nafplio","heraklion","athens","mani","limassol","ayianapa"]),("Turkish coast",["antalya","bodrum"]),("Southern Spain and Portugal",["seville","granada","alentejo"]),("Tunis",["tunis"]),("Beijing and Xi'an",["beijing","xian"]),("Samarkand and Yerevan",["samarkand","yerevan"])]
NAMES = {x[0]: x[1].split(",")[0].split(" and ")[0] for g in G for x in g[1]}
def cell(ids, p):
    fit = [i for i in ids if close(R[i, p]) == []]; cl = [i for i in ids if close(R[i, p])]
    use = fit or cl
    if not use: return f'<td class="no">{why(ids, p)}</td>'
    lab = "" if len(use) == len(ids) else " and ".join(NAMES[i] for i in use) + " only" if len(use) <= 2 else "most places" if len(use) * 2 > len(ids) else "some places"
    only = f"<span>{e(lab)}</span>" if lab else ""
    return f'<td class="{"yes" if fit else "maybe"}">{"Works" if fit else "Close call"}{only}</td>'
grid = "".join(f"<tr><th>{e(n)}</th>{''.join(cell(ids, p) for p in P)}</tr>" for n, ids in GRID)
# ---- cooler ideas
COOL = [
 ("Italy", "Food, hill towns, ruins and coast. Late May is nearly warm enough, and Rome only just misses.", [("rome","P3","Rome"),("sicily","P3","Sicily"),("sardinia","P3","Sardinia"),("amalfi","P3","Amalfi Coast and Naples"),("tuscany","P3","Tuscany"),("abruzzo","P3","Abruzzo hills")]),
 ("More Greek islands", "The two weather sources disagree most here, so the daytime range is wide.", [("chania","P3","Chania, western Crete"),("kos","P3","Kos"),("rhodes","P3","Rhodes"),("corfu","P3","Corfu")]),
 ("Spain, Croatia and Montenegro", "Old towns, mountains and coast.", [("seville","P2","Seville"),("ronda","P3","Ronda and the white villages"),("split","P3","Split, Croatia"),("montenegro","P3","Bay of Kotor, Montenegro")]),
 ("Japan", "Temples, food, hot springs and, around Easter, cherry blossom. Expect rain about one day in three.", [("tokyo","P1","Tokyo"),("kyoto","P1","Kyoto"),("kyoto","P3","Kyoto"),("setouchi","P3","Inland Sea islands and Takamatsu"),("kyushu","P3","Kyushu hot-spring towns")]),
 ("Desert and mountain stops", "Easy to pair with warmer places nearby. Pack layers for the evenings.", [("jebelakhdar","P1","Jebel Akhdar, Oman"),("petra","P1","Petra, Jordan"),("petra","P2","Petra, Jordan")]),
 ("Further afield", "Cities, wine country and highland towns.", [("capetown","P1","Cape Town"),("lijiang","P1","Lijiang, south-west China"),("kathmandu","P1","Kathmandu, Nepal"),("dharamshala","P2","Dharamshala, Indian Himalaya"),("tbilisi","P3","Tbilisi, Georgia"),("cappadocia","P3","Cappadocia, Turkey")]),
]
W = {"P1": "Easter", "P2": "Late April", "P3": "Late May"}
cool = ""
for t, d, L in COOL:
    cool += f'<tbody><tr class="g"><th colspan="7">{e(t)}<span>{e(d)}</span></th></tr>'
    for i, p, n in L:
        r = R[i, p]; assert r["round2_verdict"] == "FAIL" and r["step1_travel"] != "FAIL" and r["step2_advice"] == "PASS", (i, p)
        cool += f'<tr><td class="pl"><b>{e(n)}</b>{"".join(f' <span class="tag">{e(x)}</span>' for x in tags(r))}</td><td>{W[p]}</td><td>{day(r)}</td><td>{night(r)}</td><td>{rain(r)}</td><td>{hrs(r["london_total_h"])}</td><td>{hrs(r["melbourne_total_h"])}</td></tr>'
    cool += "</tbody>"
T = {p: rows(p) for p in P}
print({p: T[p][1:] for p in P}, file=sys.stderr)
for i, p in (("mauritius_nw","P3"),("santorini","P3"),("mykonos","P3"),("chiangmai","P1")): print(i, p, day(R[i, p]), rain(R[i, p]), file=sys.stderr)
count = lambda p: f"{T[p][1]} places fit and {T[p][2]} are close calls."
def window(p, title, dates, intro):
    return f'<section class="w"><h2>{title}<span>{dates}</span></h2><p class="lead">{intro} {count(p)}</p><table class="t">{HEAD}{T[p][0]}</table></section>'
CSS = """
@page{size:A4;margin:13mm 13mm 15mm}
*{box-sizing:border-box}
body{font:11pt/1.4 Carlito,sans-serif;color:#22302f;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font:700 27pt/1.1 Carlito,sans-serif;margin:0 0 2mm;color:#12403d}
h2{font:700 17pt/1.2 Carlito,sans-serif;margin:0 0 2mm;color:#12403d}
h2 span{font:400 12pt Carlito;color:#5d6d6b;letter-spacing:0;margin-left:3mm}
h3{font:700 11.5pt/1.3 Carlito,sans-serif;margin:5mm 0 1.5mm;color:#12403d}
p{margin:0 0 2.5mm}.cap{font-size:10pt;color:#4a5b59;margin-top:2.5mm}.sub{font-size:13pt;color:#4a5b59;margin-bottom:5mm}.lead{font-size:11.5pt;max-width:165mm;margin-bottom:3.5mm}
ul{margin:0 0 2mm;padding-left:5mm}li{margin-bottom:1.3mm}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-bottom:4mm}
.three div{border-top:2.5pt solid #1f7a72;padding-top:2mm}.three b{display:block;font-size:12pt;color:#12403d}.three i{font-style:normal;color:#5d6d6b;font-size:9pt;display:block;margin-bottom:1mm}
table{border-collapse:collapse;width:100%}
.grid th,.grid td{padding:1.35mm 2.5mm;border:1.2pt solid #fff;font-size:10.8pt;text-align:left;vertical-align:middle}
.grid thead th{color:#5d6d6b;font-weight:600;font-size:10.5pt}.grid tbody th{font-weight:700;padding-left:0;width:28%}
.grid td{width:24%;font-weight:700}.grid td span{font-weight:400;font-size:9.6pt;margin-left:1.5mm}
.yes{background:#cfe8dc;color:#0f4a35}.maybe{background:#fbe6b8;color:#5c4200}.no{background:#f1f3f2;color:#66726f;font-weight:400!important}
.pb{break-before:page}.w{margin-top:8mm}h2,.lead{break-after:avoid}.t.cool td{padding-top:.6mm;padding-bottom:.6mm}.t td:not(.pl){white-space:nowrap;padding-right:0}
.t{table-layout:fixed}.t th,.t td{text-align:left;vertical-align:top;padding:1.15mm 1.5mm;font-size:10.2pt;line-height:1.28}
.t thead th{font-size:9.4pt;color:#5d6d6b;font-weight:600;border-bottom:1pt solid #9fb0ad;vertical-align:bottom}
.t td{border-bottom:.5pt solid #dfe5e3}.t tr{break-inside:avoid}
.t .g th{background:#e9f1ef;color:#12403d;font-size:11pt;font-weight:700;padding:1mm 1.5mm;break-after:avoid}.t .g span{font-weight:400;font-size:10pt;color:#44534f;margin-left:2mm}
.t .g{break-after:avoid}.t .g .tag{font-size:9.1pt;background:#fff}
.pl b{font-size:10.6pt}.pl .d{color:#4a5b59;font-size:9.9pt;margin-left:1.8mm}
.cc{color:#7a4b00;font-size:9.7pt;margin-right:2mm}.cc b{font-size:9.7pt}.tag{display:inline-block;background:#e8eceb;color:#33413f;border-radius:2pt;font-size:9.1pt;line-height:1.2;padding:.2mm 1.4mm;margin-right:1mm}
.key{background:#f4f7f6;padding:3mm 4mm;margin:0 0 4mm;break-inside:avoid}.key h3{margin-top:0}.key dl{display:grid;grid-template-columns:30mm 1fr;gap:1mm 3mm;margin:0;font-size:10.5pt}.key dt{font-weight:700}.key dd{margin:0}
.o td:first-child{width:43%;font-weight:600}.o td{padding:1.6mm 2mm;border-bottom:.5pt solid #dfe5e3;vertical-align:top;font-size:10.8pt}.o tr{break-inside:avoid}.o td:first-child{padding-left:0}
"""
DOC = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Holiday ideas for 2027</title><style>{CSS}</style></head><body>
<h1>Holiday ideas for 2027</h1>
<p class="sub">Warm, sunny places two people could reach for a 10–12 day trip, one flying from London and one from Melbourne.</p>
<div class="three">
<div><b>Easter</b><i>21 March – 4 April</i>Deserts, the Nile, Gulf beaches, Rajasthan and the start of safari season. Europe is still cool.</div>
<div><b>Late April</b><i>17–30 April</i>Jordan, Egypt, Victoria Falls and Mozambique. The Gulf is getting very hot.</div>
<div><b>Late May</b><i>18–31 May</i>Southern Europe finally warms up: Greece, Cyprus, Turkey and southern Spain. Safaris are dry.</div>
</div>
<h3>What works when</h3>
<table class="grid"><thead><tr><th></th><th>Easter</th><th>Late April</th><th>Late May</th></tr></thead><tbody>{grid}</tbody></table>
<p class="cap">“Close call” means it only just works, or might be a little too hot, cool, rainy or far. The tables that follow say which.</p>
<section class="pb"><h2>How places got on the list</h2>
<p>More than 200 places were checked. To make the list, a place had to pass three tests:</p>
<ul>
<li><b>The journey isn't too long.</b> Up to 15 hours door to door from London and 25 from Melbourne. Slightly longer (17 and 26 at most) is a close call.</li>
<li><b>It's considered safe enough.</b> Neither the UK nor the Australian government advises against going there.</li>
<li><b>The weather is good.</b> Usually 26–32 °C by day, sunny, not too sticky and without much rain. Up to 36 °C is allowed where the heat is dry.</li>
</ul>
<p>The list isn't in order of preference. Prices, hotels and visas haven't been looked at yet.</p>
<div class="key"><h3>How to read the tables</h3><dl>
<dt>Daytime, night</dt><dd>The average warmest and coolest temperatures of the day, in °C. A range such as 26–28° means two weather sources gave different answers.</dd>
<dt>Air</dt><dd>How damp the air feels, from very dry to humid. Dry heat is much easier to be out in than the same temperature in sticky air.</dd>
<dt>Rainy days</dt><dd>On a 12-day trip, roughly how many days would have at least a light shower. It doesn't mean rain all day.</dd>
<dt>Sea</dt><dd>Average sea temperature. A dash means it isn't a seaside place.</dd>
<dt>From London, from Melbourne</dt><dd>Total journey time, including changing planes and the drive or boat at the end.</dd>
<dt>Close call</dt><dd>It only just meets a test or falls slightly short, or the two weather sources disagree. “May be too hot” means one source says so and the other doesn't.</dd>
</dl><p style="margin:2mm 0 0;font-size:10.5pt">Sunshine isn't shown because everywhere listed usually gets plenty: around 7 hours a day at the very least, and mostly 9 or more.</p></div>
</section>
{window('P1','Easter','21 March – 4 April 2027','The widest choice, mostly deserts, history, city breaks and beaches in the Middle East, plus Rajasthan. Southern Europe is only about 14–23 °C by day.').replace('<section class="w">','<section style="margin-top:7mm">')}
{window('P2','Late April','17–30 April 2027','Much of the Gulf and India is now too hot, but Jordan, Egypt and southern Africa still work. Southern Europe is about 16–25 °C by day.')}
{window('P3','Late May','18–31 May 2027','The best time for the Mediterranean, though the sea is still on the cool side. Southern African safaris are dry, with chilly mornings.')}
<section class="pb"><h2>Cooler trips worth a thought</h2><p class="lead">These pass the journey and safety tests but are cooler or wetter than the main list. They suit sightseeing, food and walking more than lying on a beach.</p>
<table class="t cool"><colgroup><col style="width:42%"><col style="width:11%"><col style="width:9%"><col style="width:9%"><col style="width:10%"><col style="width:9%"><col style="width:10%"></colgroup><thead><tr><th>Place</th><th>When</th><th>Daytime</th><th>Night</th><th>Rainy days</th><th>From London</th><th>From Melbourne</th></tr></thead>{cool}</table></section>
<section class="pb"><h2>Popular places that didn't make it</h2>
<table class="o">
<tr><td>Bali, Vietnam, Thailand, Cambodia, Malaysia, Singapore</td><td>Too humid, rainy or hot in all three periods.</td></tr>
<tr><td>Maldives, Seychelles, Zanzibar, Goa, Kerala, Sri Lanka's beaches</td><td>Too humid, and usually rainy as well.</td></tr>
<tr><td>Mauritius</td><td>Too humid at Easter and in late April. Late May might work, but the weather sources disagree: {rain(R['mauritius_nw','P3'])} rainy days in 12.</td></tr>
<tr><td>Santorini and Mykonos</td><td>Still cool in late May, at about {span([f(R[i,'P3'][k]) for i in ('santorini','mykonos') for k in ('tmax_c','station_tmax_c')])} °C by day.</td></tr>
<tr><td>Morocco, the Canaries, Madeira, the Algarve, Puglia, Dubrovnik</td><td>More than 26 hours from Melbourne.</td></tr>
<tr><td>Philippine islands, Lombok, Fiji</td><td>19 hours or more from London.</td></tr>
<tr><td>Israel, Lebanon, Saudi Arabia</td><td>Government travel warnings.</td></tr>
<tr><td>The Americas, the Caribbean, Hawaii</td><td>Left out because both people would have a long journey.</td></tr>
</table>
<p style="margin-top:3mm"><b>Just missed on distance:</b> Perth at Easter (just over 17 hours from London), and Fethiye in Turkey and Valencia in Spain in late May (just over 26 hours from Melbourne). A slightly faster flight could bring them back in.</p>
<h2 style="margin-top:8mm">Things to know before choosing</h2>
<ul>
<li><b>The Middle East is unsettled.</b> There was a conflict in the region in 2026. The UK government doesn't advise against any place listed here, but it calls the region "deeply unpredictable" and warns that flights could be disrupted. This covers the Gulf, Jordan and Egypt.</li>
<li><b>Australia says to take extra care in many of these countries.</b> That includes the Gulf countries, Jordan, Egypt, Turkey, Cyprus, India, China, South Africa, Kenya, Tanzania, Zimbabwe, Mozambique, Tunisia and Armenia. Greece, Italy, Spain, Portugal, Japan, Botswana and Uzbekistan are on its lowest level.</li>
<li><b>Some places need malaria tablets.</b> They're marked in the tables: India, Mozambique and most of the safari areas. A pharmacist or travel clinic can advise.</li>
<li><b>Dusty or hazy air</b> is common in the Gulf and along the Nile in spring, and Beijing often has poor air. It matters more for anyone with asthma.</li>
<li><b>Journey times are estimates.</b> They use December 2026 timetables, and many join flights that may not be sold as one ticket. Check real flights before getting attached to anywhere.</li>
<li><b>Busy dates:</b> Easter Sunday is 28 March. Rishikesh is near a huge Hindu festival that runs until 20 April. Japan's Golden Week holiday starts on 29 April.</li>
</ul>
<p style="color:#5d6d6b;font-size:9.8pt;margin-top:4mm">Checked 21–22 December 2026. Weather figures are long-term averages for these exact dates, not a forecast. Sources: Open-Meteo (2006–2025 weather records), national weather stations, FlightAware, GOV.UK, Smartraveller and the US Centers for Disease Control. The full version lists every place, figure and source.</p>
</section></body></html>"""
open(sys.argv[1], "w").write(DOC)
