"""Writes ../holiday_screen_2027.md: the current brief, results and still-relevant round-one findings in one file.
Tables come from ../screen_results_26h.csv; near-miss climate comes from climate.json scored with round two's rules."""
import csv, json, os, collections
R = list(csv.DictReader(open("../screen_results_26h.csv")))
CL = json.load(open("climate.json"))
PN = {"P1": "Easter", "P2": "Late April", "P3": "Late May"}
PL = {"P1": "Easter", "P2": "late April", "P3": "late May"}
for r in R: r["p"] = r["period"][:2]
BY = {(r["id"], r["p"]): r for r in R}
IDS = list(dict.fromkeys(r["id"] for r in R))
f = lambda x: float(x) if x not in ("", None) and x.replace(".", "", 1).replace("-", "", 1).isdigit() else None
OK = ("PASS", "BORDERLINE")
AM = [i for i in IDS if BY[i, "P1"]["region"] == "Americas"]
LIVE = [i for i in IDS if i not in AM]
SHORT = [i for i in LIVE if any(BY[i, p]["round2_verdict"] in OK for p in PN)]
REG = {"North-west Africa & Atlantic": "Western Mediterranean and Atlantic", "Eastern Mediterranean": "Eastern and central Mediterranean"}
REGN = lambda r: REG.get(r["region"], r["region"].replace("&", "and"))
def name(r):
    d, c = r["destination"], r["country"].split(" (")[0]
    d = {"Dead Sea (Jordan, Sweimeh resorts)": "Dead Sea (Sweimeh resorts)"}.get(d, d)
    return d if c.split(" / ")[0] in d else f"{d}, {r['country']}"
order = sorted({REGN(BY[i, "P1"]) for i in LIVE})
key = lambda i: (REGN(BY[i, "P1"]), name(BY[i, "P1"]))
nd = lambda x: x if f(x) is not None else "–"
pair = lambda r, a, b: f"{nd(r[a])} / {nd(r[b])}"
def band(x, lo, hi, tol): return "" if lo <= x <= hi else ("~" if lo - tol <= x <= hi + tol else "F")
def misses(r):
    """plain-language list of the climate limits a period misses on the model; '~' marks a miss inside the tolerance"""
    t, d, h, s, w = (f(r[k]) for k in ("tmax_c", "dewpoint_at_tmax_c", "heat_index_c", "sunshine_h", "wet_days_pct"))
    if t is None: return "no data"
    out = []
    dry = 32 < t <= 36 and d <= 18
    m = band(t, 26, 32, 1)
    if m and not dry: out.append((m == "~") * "~" + f"{'hot' if t > 32 else 'cool'} {t:g}")
    m = band(d, -99, 20, 1)
    if m: out.append((m == "~") * "~" + f"dew {d:g}")
    m = band(h, -99, 34, 1)
    if m and not dry and not any("hot" in x for x in out): out.append((m == "~") * "~" + f"heat index {h:g}")
    m = band(s, 7, 99, 1)
    if m: out.append((m == "~") * "~" + f"sun {s:g} h")
    m = band(w, 0, 25, 5)
    if m: out.append((m == "~") * "~" + f"wet {w:g}%")
    a = f(r["us_aqi_mean"])
    if a and a > 150: out.append("air quality over 500" if a > 500 else f"air quality {a:.0f}")
    return ", ".join(out)
def flags(r):
    o = []
    if r["round2_rule_used"] == "hotter-but-dry rule": o.append("hotter-but-dry rule")
    w = [n for n, k in (("London", "london_status"), ("Melbourne", "melbourne_status")) if r[k] == "BORDERLINE"]
    if w: o.append("borderline journey from " + " and ".join(w))
    if r["id"] == "jebelakhdar": o.append("judged on its station")
    elif r["round2_station_verdict"] == "FAIL": o.append("**station would fail it**")
    elif r["round2_station_verdict"] == "": o.append("no station data")
    a = f(r["pct_days_aqi_max_over_150"])
    if a and a >= 20: o.append(f"air quality peaks over 150 on {a:.0f}% of days")
    if (f(r["heat_index_c"]) or 0) > 34: o.append("heat index over 34")
    m = r["malaria"]
    if "HIGH" in m[:10]: o.append("malaria tablets advised")
    if "DISPUTED" in m[:14]: o.append("malaria status disputed")
    if (f(r["tmin_c"]) or 99) < 15: o.append("cool nights")
    if (f(r["wind_kmh"]) or 0) >= 20: o.append("windy")
    return "; ".join(o)
cnt = lambda p, v: sum(BY[i, p]["round2_verdict"] == v for i in LIVE)
T = []; A = T.append
allthree = [i for i in SHORT if all(BY[i, p]["round2_verdict"] in OK for p in PN)]
sea = [i for i in LIVE if BY[i, "P1"]["region"] == "South-East Asia" and f(BY[i, "P1"]["tmax_c"]) is not None]
seafail = [i for i in sea if i not in SHORT]
better = [r for r in R if r["round2_verdict"] == "FAIL" and r["round2_station_verdict"] in OK]
worse = [r for r in R if r["round2_verdict"] in OK and r["round2_station_verdict"] == "FAIL"]
def rng(ids, k, ps=PN): v = [f(BY[i, p][k]) for i in ids for p in ps if f(BY[i, p][k]) is not None]; return min(v), max(v)
MED = [i for i in LIVE if BY[i, "P1"]["country"] in ("Greece", "Italy", "Spain", "Croatia", "Montenegro", "Portugal", "Malta") and f(BY[i, "P1"]["tmax_c"]) is not None]
m1, m2 = rng(MED, "tmax_c", ["P1"]), rng(MED, "tmax_c", ["P2"]); s1, s2 = rng(MED, "station_tmax_c", ["P1"]), rng(MED, "station_tmax_c", ["P2"])
print("SE Asia not on list", len(seafail), "of", len(sea), [i for i in sea if i in SHORT], "dew", rng(seafail, "dewpoint_at_tmax_c"), "wet", rng(seafail, "wet_days_pct"))
print("MED Easter", m1, s1, "Late Apr", m2, s2, "| all three:", allthree)
short = lambda r: r["destination"].split(" (")[0].split(" / ")[0]
seapp = [(i, p) for i in sea for p in PN]; seahum = sum(any(k in misses(BY[x]) for k in ("dew", "wet")) for x in seapp)
assert not [i for i in sea if i in SHORT]
def tol(r):
    """fails now, but would be borderline if the hotter-but-dry rule had the usual 1 degree tolerance"""
    v = [f(r[k]) for k in ("tmax_c", "dewpoint_at_tmax_c", "sunshine_h", "wet_days_pct", "us_aqi_mean")]
    if None in v or r["round2_verdict"] != "FAIL" or r["step1_travel"] == "FAIL": return False
    b = [band(v[0], -99, 36, 1), band(v[1], -99, 18, 1), band(v[2], 7, 99, 1), band(v[3], 0, 25, 5)]
    return v[0] > 32 and v[4] <= 150 and "F" not in b and b.count("~") == 1
soft = [r for r in R if r["region"] != "Americas" and tol(r)]
nost = sorted({short(r) for r in R if r["region"] != "Americas" and f(r["tmax_c"]) is not None and f(r["station_tmax_c"]) is None})
print("SE Asia humid/wet", seahum, "of", len(seapp), "| tolerance would add", [(short(r), r["p"]) for r in soft])
print("better", len(better), "worse", len(worse))
A(f"""# 2027 holiday screen: the brief and the results in one place

Current to 22 December 2026. This file replaces the earlier reports as the one to read. It holds the rules as they stand now, the latest results, and the round-one findings that still apply. It covers research only: no bookings, no prices, no ranking and no recommendation.

## 1. Where things stand

- **{len(IDS)} places have been checked and {len(SHORT)} qualify in at least one period.** Easter has {cnt('P1','PASS')} passes and {cnt('P1','BORDERLINE')} borderlines, late April {cnt('P2','PASS')} and {cnt('P2','BORDERLINE')}, and late May {cnt('P3','PASS')} and {cnt('P3','BORDERLINE')}.
- **Easter and late April mean the Gulf, Egypt, Jordan, India or southern Africa.** Southern Europe is too cool then: average highs are {m1[0]:.0f}–{m1[1]:.0f} °C at Easter and {m2[0]:.0f}–{m2[1]:.0f} °C in late April, against a 26 °C minimum.
- **Late May is when southern Europe opens up.** Greece, Cyprus, Turkey and southern Spain are on the list. Rome passes on weather-station data but fails on the climate model.
- **These qualify in all three periods:** {', '.join(BY[i,'P1']['destination'].split(' (')[0].split(' / ')[0] for i in sorted(allthree, key=key))}.
- **All {len(sea)} South-East Asian places that passed travel fail on climate,** including Vietnam, Bali and Thailand. Humidity or rain is over the limit in {seahum} of their {len(seapp)} place-periods; heat accounts for the others.
- **Some near misses are worth a flight check.** Perth has the right climate at Easter but is 17.1 h from London. Fethiye and (only just) Valencia do in late May, but both are 26.1 h from Melbourne. Section 6 has the full list.
- **Two data sources often disagree.** Using weather stations instead of the climate model would add {len(better)} results and remove {len(worse)}. Section 5 lists them all.

### Shortlist at a glance

Listed by region, not ranked. A dagger (†) means the nearest weather station would fail that result. Failed periods show the reason; a tilde (~) marks a miss within the tolerance. Hours are door to door.

| Place | Easter | Late April | Late May | London h | Melbourne h |
|---|---|---|---|---|---|
""")
reg = None
for i in sorted(SHORT, key=key):
    r = BY[i, "P1"]
    if REGN(r) != reg: reg = REGN(r); A(f"| **{reg}** | | | | | |\n")
    cells = []
    for p in PN:
        q = BY[i, p]; v = q["round2_verdict"]
        cells.append({"PASS": "**Pass**", "BORDERLINE": "Borderline"}[v] + ("†" if q["round2_station_verdict"] == "FAIL" else "") if v in OK else (f"cool {q['station_tmax_c']} (station)" if i == "jebelakhdar" else misses(q)))
    b = lambda s: r[s + "_total_h"] + (" (borderline)" if r[s + "_status"] == "BORDERLINE" else "")
    A(f"| {name(r)} | " + " | ".join(cells) + f" | {b('london')} | {b('melbourne')} |\n")
A("""
## 2. The brief as it stands now

### The trip

- Two people, 10–12 days together in 2027. One flies from London, the other from Melbourne.
- Each place is screened separately for three periods:
  - **Easter:** 21 March – 4 April 2027 (Easter Sunday is 28 March).
  - **Late April:** 17–30 April 2027.
  - **Late May:** 18–31 May 2027.

### Choosing places

- Places are specific: a city, resort area, island, safari area or stretch of coast, not a country. Coasts with different climates are listed separately.
- Cast wide, and include places just outside the limits so that the limits are tested.
- Don't drop anything in advance because of its expected weather or flights.
- **No North or South America.** Hawaii and the Caribbean are out too.

### Step 1: travel time

| | Pass | Borderline | Fail |
|---|---|---|---|
| From any London airport | up to 15 h | 15–17 h | over 17 h |
| From Melbourne | up to 25 h | 25–26 h | over 26 h |

- Count flights, layovers and the transfer to the destination itself. Any number of connections is allowed.
- Use real published itineraries. If 2027 schedules aren't out, use current ones and say so.
- Where no published connection exists, allow at least 1.5 hours for it.
- Record the routing, airlines, flight time, layovers, transfer time, total and source for each origin.
- Only places that pass or are borderline go on to Steps 2 and 3.

### Step 2: government advice

A place fails if any of these covers it or its airport transfer route:

- UK Foreign Office (FCDO) advice against "all travel" or "all but essential travel".
- Australian Smartraveller Level 3 ("Reconsider your need to travel") or Level 4 ("Do not travel").

Record each level and the date it was checked.

### Step 3: climate

Averages for the exact dates of each period over the 20 years 2006–2025.

| Measure | Pass | Borderline if it misses by up to |
|---|---|---|
| Average daily high | 26–32 °C | 1 °C |
| Dew point at the hottest hour | 20 °C or lower | 1 °C |
| Heat index at the daily high | 34 °C or lower | 1 °C |
| Sunshine | 7 h a day or more | 1 h |
| Wet days (1 mm or more) | 25% of days or fewer | 5 percentage points |
| Typical US air quality index | 150 or lower | no tolerance |

- **Hotter but dry also passes:** an average high above 32 °C and up to 36 °C, if the dew point is 18 °C or lower.
- Two or more borderline climate values make a fail.
- Check temperature, sunshine and rain days against weather-station averages, and report both where they disagree.
- Report but don't exclude on: sea temperature (24 °C or more is comfortable), wind (flag 20 km/h or more) and overnight low (flag below 15 °C).
- Flag cyclones, monsoon or wet season, smoke, haze, dust and malaria, each with a source.

### The second track

Places that miss the climate limits can still be suggested for a different kind of holiday, if they pass travel and advice. Section 4 covers these.

### Reporting rules

- Never fill a gap from memory. Write "no data" and say why. Every number needs a source.
- Never drop a place without recording where it failed and why.
- Don't rank, recommend, or research prices, accommodation, entry rules or visas.
- Put reports in the conversation as well as in the repository.

### What changed from the original brief

| Rule | Originally | Now |
|---|---|---|
| Americas | Included, via US west-coast or Texas airports | Excluded, with Hawaii and the Caribbean |
| Melbourne limit | 22 h, with 21–23 h borderline | 25 h, with 25–26 h borderline |
| Average high | 26–32 °C only | Up to 36 °C if the dew point is 18 °C or lower |
| Cooler places | Failed | Can be suggested for a different kind of trip |

A 22-hour London limit was tested in round one and not adopted. Outside the Americas it added only Perth, at Easter.

### Judgement calls that affect the results

""")
assert all(f(r["heat_index_c"]) <= 35 for r in R if r["round2_verdict"] in OK)
hi = [r for r in R if r["round2_verdict"] in OK and (f(r["heat_index_c"]) or 0) > 34]
pl = lambda rs: ", ".join(f"{r['destination'].split(' (')[0].split(' / ')[0]} ({PL[r['p']]})" for r in rs)
A(f"""| Choice made | Effect |
|---|---|
| "25 hours, to 26 hours" is read as pass up to 25 h and borderline to 26 h | A stricter reading, with 25 h as the cap, would remove {pl_ids if (pl_ids := ', '.join(BY[i,'P1']['destination'].split(' (')[0].split(' / ')[0].split(' and ')[0] for i in sorted(SHORT, key=key) if BY[i,'P1']['melbourne_status'] == 'BORDERLINE')) else ''} |
| The heat-index limit is not enforced on the hotter-but-dry rule, because 35–36 °C with a 14–18 °C dew point always exceeds it | Enforcing it at 34 °C would downgrade {pl(hi)} to borderline |
| The hotter-but-dry limits (36 °C, 18 °C dew point) have no tolerance | Allowing 1 °C would make these borderline: {pl(soft)} |
| The climate model decides, as the brief asks, except at Jebel Akhdar | See section 5. Jebel Akhdar uses its station because the model square averages in much lower ground |
| Borderline travel is not counted towards the "two borderlines" rule | Tarangire stays on the list with borderline rain and two borderline journeys |

""")
A("## 3. Shortlist in detail\n\nPairs are climate model / nearest weather station. A dash means no data or not applicable (inland places have no sea or wind figure). Travel is London / Melbourne hours. \"Cool nights\" means an average low under 15 °C on the model. Listed by region, not ranked.\n\n")
H = "| Place | Result | High °C | Low °C | Dew point °C | Heat index °C | Sun h/day | Wet days % | Sea °C | Wind km/h | Travel h | Flags |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n"
for p in PN:
    S = [i for i in sorted(SHORT, key=key) if BY[i, p]["round2_verdict"] in OK]
    A(f"### {PN[p]}: {cnt(p,'PASS')} pass, {cnt(p,'BORDERLINE')} borderline\n\n" + H)
    for i in S:
        r = BY[i, p]
        A(f"| {name(r)} | {r['round2_verdict'].capitalize()} | {pair(r,'tmax_c','station_tmax_c')} | {pair(r,'tmin_c','station_tmin_c')} | {r['dewpoint_at_tmax_c']} | {r['heat_index_c']} | {pair(r,'sunshine_h','station_sunshine_h')} | {pair(r,'wet_days_pct','station_wet_days_pct')} | {nd(r['sea_temp_c'])} | {nd(r['wind_kmh'])} | {r['london_total_h']} / {r['melbourne_total_h']} | {flags(r)} |\n")
    A("\n")
TH = [
 ("Hill towns, ruins and coast by car: Greece and Cyprus", "Late May is the only period warm enough for the main list. Late April is the cooler version. On several islands the station reads much warmer than the model.", [("nafplio","P3"),("heraklion","P3"),("athens","P3"),("mani","P3"),("limassol","P3"),("chania","P3"),("kos","P3"),("rhodes","P3"),("corfu","P3"),("kefalonia","P3"),("heraklion","P2"),("nafplio","P2")]),
 ("Hill towns, food and wild beaches: Italy", "Late May is the only period close to warm enough. Rome passes on its station; Sicily and Sardinia are borderline on theirs. Puglia and the coast near Vasto are over 26 h from Melbourne.", [("rome","P3"),("sicily","P3"),("sardinia","P3"),("amalfi","P3"),("tuscany","P3"),("abruzzo","P3"),("rome","P2"),("sicily","P2")]),
 ("Old cities, white villages and mountains: southern Spain and Portugal", "Seville and Granada meet the climate limits in late May; only the Melbourne journey is borderline. Seville in late April is borderline on station data.", [("seville","P3"),("granada","P3"),("alentejo","P3"),("ronda","P3"),("seville","P2"),("granada","P2")]),
 ("Coast and mountains by car: Croatia and Montenegro", "Late May is about 25 °C on station data, with rain on about three days in ten. Dubrovnik is over the Melbourne limit.", [("split","P3"),("montenegro","P3")]),
 ("Mountains, desert and coast by car: Oman", "At Easter, Nizwa, the Wahiba dunes and the Muscat coast are on the main list and the Jebel Akhdar plateau is the cool stop between them. The rose harvest there runs from March to early May and peaks in April. By late April the lowlands are too hot.", [("nizwa","P1"),("wahiba","P1"),("muscat","P1"),("jebelakhdar","P1"),("jebelakhdar","P2")]),
 ("Ruins, canyon walks and desert camps: Jordan", "Petra is cool and very dry at Easter and in late April, with cold nights.", [("wadirum","P2"),("deadsea_jo","P2"),("petra","P3"),("wadirum","P3"),("petra","P1"),("petra","P2")]),
 ("Coast and inland Turkey", "The coast is warm enough in late May. Cappadocia is cool, with high rain counts in all three periods.", [("antalya","P3"),("bodrum","P3"),("cappadocia","P3")]),
 ("Safari", "Pilanesberg is described as malaria-free by safari operators, not by an official source seen here.", [("vicfalls","P2"),("chobe","P2"),("kruger","P2"),("waterberg","P2"),("mara","P3"),("serengeti","P3"),("pilanesberg","P2"),("waterberg","P3"),("pilanesberg","P3")]),
 ("Small towns, food and hot springs: Japan", "It misses on rain (about one day in three), on sunshine by the stations, and on temperature at Easter. In late May Kyoto, Kyushu and the Inland Sea reach about 26 °C on station data. A private forecast puts full blossom at 27 March in Tokyo and 1 April in Kyoto. Golden Week runs from 29 April to 5 May.", [("setouchi","P1"),("setouchi","P3"),("kyushu","P1"),("kyushu","P3"),("tokyo","P1"),("tokyo","P3"),("kyoto","P1"),("kyoto","P3")]),
 ("Wine country and coast: the Cape", "Easter is the only period that works; it turns cooler and wetter after that. Harvest is usually over by late March.", [("winelands","P1"),("capetown","P1"),("capetown","P2"),("winelands","P2")]),
 ("Highland walking and old towns: Yunnan and the Himalaya", "Lijiang and Dali are mild and fairly sunny in spring, before rain builds in May. Kathmandu has smoke from forest fires in this season.", [("lijiang","P1"),("dali","P1"),("lijiang","P2"),("dali","P2"),("kathmandu","P1"),("dharamshala","P2"),("paro","P1")]),
 ("Wine, monasteries and mountains: the Caucasus", "Late May is by far the warmest of the three periods. Yerevan is the driest of the three places; Tbilisi and Kakheti have rain on about a third of days or more.", [("yerevan","P3"),("tbilisi","P3"),("kakheti","P3")]),
]
A("## 4. Cooler trips of a different kind\n\nEverything here passes travel and advice but misses at least one climate limit on the model. Pairs are climate model / weather station.\n\n")
for title, text, keys in TH:
    on = [k for k in keys if BY[k]["round2_verdict"] in OK]; off = [k for k in keys if k not in on]
    A(f"### {title}\n\n{text}\n\n")
    if on: A("On the main list: " + ", ".join(f"{BY[k]['destination'].split(' (')[0].split(' / ')[0]} ({PL[k[1]]})" for k in on) + ".\n\n")
    A("| Place | Period | High °C | Low °C | Sun h/day | Wet days % | Travel h | Misses on the model | Station result |\n|---|---|---|---|---|---|---|---|---|\n")
    for k in off:
        r = BY[k]
        why = f"cool {r['station_tmax_c']} (judged on station)" if k[0] == "jebelakhdar" else misses(r)
        A(f"| {name(r)} | {PN[k[1]]} | {pair(r,'tmax_c','station_tmax_c')} | {pair(r,'tmin_c','station_tmin_c')} | {pair(r,'sunshine_h','station_sunshine_h')} | {pair(r,'wet_days_pct','station_wet_days_pct')} | {r['london_total_h']} / {r['melbourne_total_h']} | {why} | {(r['round2_station_verdict'] or 'no data').capitalize()} |\n")
    A("\n")
A(f"""## 5. Where the two climate sources disagree

The model (ERA5) decides the results. Its grid squares can be part sea or average in high ground, it usually shows 1–3 h more sun a day than stations measure, and it counts more light rain, especially in the tropics and mountains. **On coasts, small islands and hills, the station is the better guide.** Station dew points are rarely published, so the station result reuses the model's dew point.

""")
def stn(title, rows, last):
    A(f"### {title}\n\n| Place | Period | High °C | Sun h/day | Wet days % | Station result | {last} |\n|---|---|---|---|---|---|---|\n")
    for r in sorted(rows, key=lambda r: (r["p"], name(r))):
        A(f"| {name(r)} | {PN[r['p']]} | {pair(r,'tmax_c','station_tmax_c')} | {pair(r,'sunshine_h','station_sunshine_h')} | {pair(r,'wet_days_pct','station_wet_days_pct')} | {r['round2_station_verdict'].capitalize()} | {misses(r) if r['round2_verdict'] == 'FAIL' else r['round2_verdict'].capitalize()} |\n")
    A("\n")
stn(f"Off the list, but the station says pass or borderline ({len(better)})", better, "Model misses on")
stn(f"On the list, but the station says fail ({len(worse)})", worse, "Model result")
dn = [r for r in R if r["round2_verdict"] == "PASS" and r["round2_station_verdict"] == "BORDERLINE"]
up = [r for r in R if r["round2_verdict"] == "BORDERLINE" and r["round2_station_verdict"] == "PASS" and r["step1_travel"] == "PASS"]
A(f"### On the list either way, but at a different level\n\n- **Pass on the model, borderline on the station:** {pl(dn)}.\n- **Borderline on the model, pass on the station:** {pl(up)}.\n\n")
A("## 6. Journeys to check in Google Flights\n\nTimes come from December 2026 timetables. \"Constructed\" means two or more separately published flights joined with at least 90 minutes between them; nobody may sell them as one ticket.\n\n### On the shortlist with a borderline journey\n\n| Place | From | Total h | Route | Type |\n|---|---|---|---|---|\n")
for i in sorted(SHORT, key=key):
    r = BY[i, "P1"]
    for s in ("london", "melbourne"):
        if r[s + "_status"] == "BORDERLINE":
            A(f"| {name(r)} | {s.capitalize()} | {r[s+'_total_h']} | {r[s+'_routing'].split(' + ')[0]} | {r[s+'_itinerary_type']} |\n")
os.environ["SCREEN_EXTRA"] = "2"
from climate import rh_from, heat_index_c
src = open("round2.py").read(); ns = {}; exec(src[src.index("num = lambda"):src.index("out = []")], ns)
A("\n### Just over a limit (by half an hour or less)\n\nThese fail on travel, but the gap is close to the error in the estimates. The climate columns show what the model would say if the journey worked. Advice and air quality were not scored for them.\n\n| Place | London h | Melbourne h | Route on the long side | Easter | Late April | Late May |\n|---|---|---|---|---|---|---|\n")
near = []
for i in LIVE:
    r = BY[i, "P1"]; l, m = f(r["london_total_h"]), f(r["melbourne_total_h"])
    if r["step1_travel"] == "FAIL" and l and m and max(l - 17, m - 26) <= 0.5: near.append(i)
for i in sorted(near, key=key):
    r = BY[i, "P1"]; s = "london" if f(r["london_total_h"]) > 17 else "melbourne"; c = []
    for p in PN:
        x = (CL.get(i) or {}).get(p)
        c.append(ns["score"](*(round(x[k], 1) for k in ("tmax", "td_at_max", "hi", "sun", "wet_pct")))[0].capitalize() + f" ({x['tmax']:.1f} °C)" if x else "no data")
    A(f"| {name(r)} | {r['london_total_h']} | {r['melbourne_total_h']} | {r[s+'_routing'].split(' + ')[0]} | " + " | ".join(c) + " |\n")
A("""
## 7. Advice and hazards

### Government advice for countries in sections 3 and 4

None of these places is under UK advice against travel. FCDO pages were checked on 21–22 December 2026. Smartraveller blocks automated access, so its levels come from search-result summaries. **Read both pages for any finalist.**

| Country | Smartraveller level | Level last updated | FCDO page updated |
|---|---|---|---|
""")
import re
seen = {}
for i in SHORT + [k[0] for th in TH for k in th[2]]: seen.setdefault(BY[i, "P1"]["country"], BY[i, "P1"])
for c, r in sorted(seen.items()):
    d = re.search(r"~?\d{2} [A-Z][a-z]{2} 2026|Dec 2026", r["smartraveller_updated"]); A(f"| {c} | {r['smartraveller_level']} | {d.group(0) if d else 'no data'} | {r['fcdo_page_updated']} |\n")
A("""
- **The Gulf, Jordan and Egypt** sit in a region the FCDO calls "deeply unpredictable" after the conflict that began in early 2026. It warns of airspace closures and flight disruption. Earlier in 2026 the UAE, Qatar, Oman and Jordan were at Smartraveller Level 3; they are now at Level 2.

### Seasonal hazards on the shortlist

| Hazard | Where and when | Source |
|---|---|---|
| Malaria, tablets recommended by the CDC | India below 2,000 m; Kruger; Chobe; Victoria Falls; Vilanculos; Masai Mara; Serengeti and Tarangire below 1,800 m | [CDC Yellow Book](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html) |
| Malaria, disputed | Waterberg is sold as malaria-free, but the CDC reported cases in the west of the district after 2017 and recommends tablets there | [CDC](https://wwwnc.cdc.gov/travel/yellowbook/2024/itineraries/south-africa) |
| Malaria, low risk | Oman: rare cases, no tablets advised | [CDC Yellow Book](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html) |
| Desert dust | Gulf at Easter (end of the February–March season); Egypt March to June; Jordan, peaking in April | [The National](https://www.thenationalnews.com/uae/environment/dust-storms-prompt-concerns-over-uae-s-air-quality-1.755594), [Climate of Egypt](https://en.wikipedia.org/wiki/Climate_of_Egypt), [NASA](https://science.nasa.gov/earth/earth-observatory/mediterranean-dust-storm) |
| Saharan dust | Greece, Cyprus and southern Turkey, peaking in spring | [ACP study](https://acp.copernicus.org/articles/26/12395/2026/) |
| Pre-monsoon dust storms | Rajasthan, March to May | [Mongabay India](https://india.mongabay.com/2018/05/dust-storms-may-increase-in-india-due-to-climate-change/) |
| Forest-fire smoke | Rishikesh and Corbett at Easter and in late April | [Devdiscourse](https://www.devdiscourse.com/article/headlines/3889652-uttarakhand-forest-fires-affect-144-hectares-since-feb-hoteliers-fear-losses-ahead-of-peak-season) |
| End of the rainy season | Kruger, Chobe and Victoria Falls at Easter; Masai Mara, Serengeti and Tarangire in late May | [SANParks](https://www.sanparks.org/parks/kruger/tourism/climate.php), [Botswana Tourism](https://botswanatourism.co.bw/climate), [Climate of Zambia](https://en.wikipedia.org/wiki/Climate_of_Zambia) |
| Cyclones | Only Mount Abu in late May has any on record: 2 storms within 300 km in 45 years | [IBTrACS](https://www.ncei.noaa.gov/products/international-best-track-archive) |
| Crowds | Haridwar, 25 km from Rishikesh, hosts the Ardh Kumbh Mela from 14 January to 20 April 2027. Holi is about 22 March 2027 in India | [ThePrint](https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/), [Office Holidays](https://www.officeholidays.com/countries/india/2027) |

Dust, haze and wet seasons were not researched separately for the 24 places added last (southern Europe, Tunis and rural Japan). Air-quality peaks are flagged in section 3.

## 8. What failed and why

""")
adv = [i for i in LIVE if BY[i, "P1"]["step1_travel"] != "FAIL" and BY[i, "P1"]["step2_advice"] != "PASS"]
trv = [i for i in LIVE if BY[i, "P1"]["step1_travel"] == "FAIL"]
cli = [i for i in LIVE if i not in adv + trv + SHORT]
assert len(adv) + len(trv) + len(cli) + len(SHORT) + len(AM) == len(IDS) == 219
A(f"Of {len(IDS)} places, {len(SHORT)} are on the shortlist, {len(cli)} fail on climate in every period, {len(trv)} fail on travel, {len(adv)} fail on advice and {len(AM)} are excluded as Americas.\n\n### Failed on climate in every period ({len(cli)})\n\nValues are from the climate model and show only the limits missed. \"Dew\" is the dew point in °C, \"wet\" is the share of wet days, and a tilde (~) is a miss within the tolerance; two of those make a fail.\n\n| Place | Easter | Late April | Late May |\n|---|---|---|---|\n")
reg = None
for i in sorted(cli, key=key):
    r = BY[i, "P1"]
    if REGN(r) != reg: reg = REGN(r); A(f"| **{reg}** | | | |\n")
    A(f"| {name(r)} | " + " | ".join(misses(BY[i, p]) for p in PN) + " |\n")
A(f"\n- **Salalah at Easter** meets the climate limits and fails only on modelled air quality, which is mostly desert dust and swings widely: yearly averages were 57, 303, 236 and 160.\n- **Air-quality figures** are modelled averages of the US index, whose scale stops at 500. Higher values are shown as \"over 500\".\n\n### Failed on travel ({len(trv)})\n\n| Place | London h | Melbourne h |\n|---|---|---|\n")
for i in sorted(trv, key=lambda i: name(BY[i, "P1"])):
    r = BY[i, "P1"]; b = lambda s, lim: (f"**{r[s]}**" if f(r[s]) > lim else r[s]) if f(r[s]) is not None else "no itinerary found"
    A(f"| {name(r)} | {b('london_total_h', 17)} | {b('melbourne_total_h', 26)} |\n")
A("\nBold marks the side over its limit.\n\n### Failed on government advice (" + str(len(adv)) + ")\n\n| Place | Reason |\n|---|---|\n")
for i in sorted(adv, key=key): A(f"| {name(BY[i,'P1'])} | {BY[i,'P1']['step2_reason']} |\n")
A(f"\n### Excluded as Americas ({len(AM)})\n\n" + ", ".join(sorted(BY[i, "P1"]["destination"] for i in AM)) + ". Several passed the original screen; the values are in `screen_results.csv`.\n")
ktm = " ".join(x for x in BY["kathmandu", "P1"]["haze_source"].split() if x.startswith("http"))
con = {s: sum(BY[i, "P1"][s + "_itinerary_type"] == "constructed" for i in SHORT) for s in ("london", "melbourne")}
A(f"""
## 9. How far to trust this

- **Flight schedules are from the week of 21 December 2026.** Spring 2027 timetables weren't available. Routes that run only in summer are missing, so some journeys could be shorter than shown.
- **Many journeys are constructed.** On the shortlist, {con['london']} London and {con['melbourne']} Melbourne journeys out of {len(SHORT)} are joined from separate flights. They assume daily operation and that a connection would be sold or protected; neither was verified.
- **Travel times leave things out.** Check-in and getting to the home airport aren't counted. Road times are free-flow, without traffic or border delays. Some safari flights and boats run only at fixed times and could force an overnight stop.
- **Only the main hubs were searched** (listed in `screen_work/make_pairs2.py` and `screen_work/travel_extra3.py`), and London City airport wasn't. A faster route may exist.
- **Air quality is modelled, not measured,** and covers only 2023–2026.
- **Sea temperature** also covers only 2023–2026, from the nearest sea cell. Treat it as a rough guide.
- **Station rain days** use different thresholds, some below 1 mm, so station rain figures can be overstated.
- **Each place is one chosen point.** Another point nearby can fall in a different model square.
- **Advice can change** before travel.

Gaps in the data:

- No itinerary was found to Bagan or South Luangwa.
- No usable station table was found for {', '.join(nost)}. For Wadi Rum the nearest table is at sea level and wasn't used.
- Many station tables have no sunshine figures.
- Malaria status for Montenegro wasn't found.

## 10. Method and sources

- **Travel:** the fastest published itinerary, or legs joined through hubs by time of day with at least 90 minutes between them, plus the transfer. Up to two connections were joined for Mediterranean places.
- **Climate:** one daily record per year for each period's own dates. The high is the day's highest hourly temperature, and the dew point is taken at that hour.
- **Heat index:** the US National Weather Service method, calculated each day and then averaged.
- **Stations:** monthly normals placed mid-month and interpolated to each day, then averaged over the period's dates.
- **Cyclones:** storms of 34 knots or more passing within 300 km on the period's dates, 1981–2025.

| What | Source | Accessed (2026) |
|---|---|---|
| Flights | [FlightAware Flight Finder](https://www.flightaware.com/live/findflight) | 21–22 December |
| Road transfers | [OSRM](https://router.project-osrm.org) on OpenStreetMap | 21–22 December |
| Other transfers | Operator timetables; links in the CSV | 21 December |
| UK advice | [GOV.UK travel advice](https://www.gov.uk/foreign-travel-advice) | 21–22 December |
| Australian advice | [Smartraveller](https://www.smartraveller.gov.au/destinations), through search summaries | 21–22 December |
| Climate model | [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api), ERA5, 2006–2025 | 21–22 December |
| Weather stations | Wikipedia climate tables, which cite national weather services; page per row in the CSV | 21–22 December |
| Sea temperature | [Open-Meteo Marine API](https://open-meteo.com/en/docs/marine-weather-api) | 21–22 December |
| Air quality | [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api) (CAMS) | 21–22 December |
| Cyclones | [IBTrACS v04r01](https://www.ncei.noaa.gov/products/international-best-track-archive), NOAA | 21–22 December |
| Malaria | [CDC Yellow Book](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html); TravelHealthPro refused access | 21–22 December |

Sources for the trip notes in section 4:

- Oman rose harvest: [Zawya](https://www.zawya.com/en/business/travel-and-tourism/spring-rose-season-boosts-tourism-in-adakhiliyah-oman-si9qn8wj), [Anantara](https://www.anantara.com/jabal-akhdar/experiences/rose-water-of-al-jabal-al-akhdar)
- Japan: [blossom forecast](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/17/cherry-blossoms-expected-to-bloom-earlier-across-japan-in-2027-tokyo-to-kick-off-season-on-march-19), [Golden Week dates](https://www.nippon.com/en/japan-data/h02794/)
- Cape harvest: [Afar](https://www.afar.com/travel-tips/the-essential-guide-to-the-cape-winelands), [Scott Dunn](https://www.scottdunn.com/sg/south-africa/guides/wine-regions)
- Kathmandu smoke: {ktm}
- Yunnan seasons: [China Highlights](https://www.chinahighlights.com/lijiang/weather/may.htm)
- Pilanesberg malaria claims: [Discover Africa](https://www.discoverafrica.com/safaris/malaria-free-safaris/), [Africa Geographic](https://africageographic.com/stories/the-best-malaria-free-safari-destinations/)

`screen_results_26h.csv` holds every value, status and source, with one row per place per period. The earlier reports are kept only as a record.
""")
open("../holiday_screen_2027.md", "w").write("".join(T))
print("near", near)
