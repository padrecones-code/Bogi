"""Writes ../screen_report_round2.md and ../screen_results_round2.csv from round2.json and rows_r2.json."""
import csv, json
O = json.load(open("round2.json")); R = json.load(open("rows_r2.json"))
BY = {(o["id"], o["period"]): o for o in O}
from candidates_extra import C2
NEW = {c[0] for c in C2}
P = {"P1": "Easter (21 Mar–4 Apr)", "P2": "Late April (17–30 Apr)", "P3": "Late May (18–31 May)"}
n = lambda x: f"{x}" if isinstance(x, (int, float)) else "no data"
pair = lambda a, b: f"{n(a)} / {n(b)}"
HEAD = "| Place | High °C ERA5 / station | Low °C ERA5 / station | Dew pt °C | Heat index °C | Sun h ERA5 / station | Wet days % ERA5 / station | London h | Melbourne h | Notes |\n|---|---|---|---|---|---|---|---|---|---|\n"
def row(o, notes):
    return f"| {o['destination']}, {o['country']} | {pair(o['high'], o['st_high'])} | {pair(o['low'], o['st_low'])} | {o['dew']} | {o['heat_index']} | {pair(o['sun'], o['st_sun'])} | {pair(o['wet'], o['st_wet'])} | {o['london_h']} | {o['melbourne_h']} | {notes} |\n"
def flags(o):
    f = []
    if o["verdict"] == "BORDERLINE":
        w = [k for k, v in (("London travel", o["london_status"]), ("Melbourne travel", o["melbourne_status"])) if v == "BORDERLINE"]
        f.append("borderline: " + ", ".join(w + ([o["why"].replace(" BORDERLINE", "").replace("_", " ")] if o["why"] else [])))
    if o["station_verdict"] == "FAIL": f.append("**fails on station data**")
    if o["station_verdict"] is None: f.append("no station table")
    if o["heat_index"] > 34: f.append("heat index over 34")
    if isinstance(o["aqi_days"], (int, float)) and o["aqi_days"] >= 20: f.append(f"AQI peaks above 150 on {o['aqi_days']}% of days")
    if str(o["malaria"]).startswith(("HIGH", "DISPUTED")) or "HIGH" in str(o["malaria"])[:12]: f.append("malaria area")
    if o["id"] in NEW: f.append("new this round")
    if o["route"] == "original": f.append("meets the original temperature rule")
    return "; ".join(f)
t = ["""# Holiday destination screen, 2027: round two

Research only: no bookings, no prices, no ranking. Prepared 22 December 2026. It builds on `screen_report.md`; methods and sources are the same unless stated here.

## What changed

- **North and South America are out**, along with Hawaii and the Caribbean.
- **Track 1, hotter but dry.** An average high above 32 °C and up to 36 °C now passes if the dew point at the hottest hour is 18 °C or lower. Travel, advice, sunshine, rain and air-quality limits are unchanged. Places inside the original 26–32 °C band are judged by the original rules.
- **The 34 °C heat-index limit is reported but not enforced for these hotter places.** It contradicts the new rule: 35–36 °C with a 14–18 °C dew point gives a heat index of roughly 35–39 °C.
- **Track 2, cooler places for a different kind of trip.** These miss the climate rules but pass travel and advice.
- **45 places were added**, so 195 have now been checked. The first round left out several that pass even the original rules (Mount Abu, Rishikesh, Waterberg, Beijing). That was a gap in the original list.

## How to read the tables

- "ERA5 / station" gives the 2006–2025 reanalysis average for the exact dates, then the nearest weather station's long-term normals interpolated to those dates. Where they disagree in hills or on coasts, trust the station more.
- Hours are door to door. A travel time of 15–17 h from London or 21–23 h from Melbourne is borderline.
- ERA5 overstates sunshine compared with stations, by about 1.5–3 h a day in dry places and more in cloudy ones. It also overcounts light rain in mountains.
- Jebel Akhdar is judged on its station at Saiq, because the ERA5 square averages in much lower ground. Wadi Rum has no usable station; the nearest table is Aqaba, at sea level.

"""]
t.append("## Track 1: warm to hot, and dry\n\n")
for p in P:
    L = [o for o in O if o["period"] == p and o["verdict"] in ("PASS", "BORDERLINE")]
    t.append(f"### {P[p]}\n\n")
    for v in ("PASS", "BORDERLINE"):
        S = sorted([o for o in L if o["verdict"] == v], key=lambda o: o["destination"])
        t.append(f"**{v.capitalize()} ({len(S)})**\n\n" + HEAD + "".join(row(o, flags(o)) for o in S) + "\n")
TH = [
 ("Mountains, desert and coast by car: Oman", "Base near Nizwa, go up to the Jebel Akhdar plateau, sleep in the Wahiba dunes, finish on the coast. The plateau is far cooler than the lowlands. The rose harvest runs from March to early May and peaks in April. By late April the desert is too hot and Muscat is just over the limit.", [("jebelakhdar","P1"),("nizwa","P1"),("wahiba","P1"),("muscat","P1"),("jebelakhdar","P2"),("nizwa","P2"),("muscat","P2")]),
 ("Ruins, canyon walks and desert camps: Jordan", "Petra is cool and very dry at Easter and in late April, with cold nights. The Dead Sea and Wadi Rum are warm in the same fortnight. The FCDO calls the wider region deeply unpredictable.", [("petra","P1"),("petra","P2"),("wadirum","P2"),("deadsea_jo","P2"),("petra","P3"),("wadirum","P3")]),
 ("Hill towns, ruins and food by car: Greece and Cyprus", "Late May passes on climate; the only problem is a borderline Melbourne journey. Late April is the cooler version. Most Greek islands remain out of reach of the Melbourne limit.", [("nafplio","P2"),("nafplio","P3"),("athens","P3"),("limassol","P2"),("limassol","P3")]),
 ("Wine country and coast: the Cape", "Easter is the only one of the three periods that works; it turns cool and wet later. Harvest is usually over by late March. Cape Town Easter highs miss the original limit by about 1–1.5 °C.", [("capetown","P1"),("winelands","P1"),("capetown","P2"),("winelands","P2")]),
 ("Palaces, lakes and a hill station: southern Rajasthan", "Udaipur and Jodhpur are hot and very dry at Easter; Mount Abu is several degrees cooler. Holi is about 22 March 2027. CDC recommends malaria tablets for India below 2,000 m.", [("udaipur","P1"),("mountabu","P1"),("jodhpur","P1"),("mountabu","P2")]),
 ("Highland walking and old towns: Yunnan and the Himalaya", "Lijiang and Dali are mild and fairly sunny in spring, before rain builds in May. Kathmandu has smoke from forest fires in this season. Bhutan is cooler and showery.", [("lijiang","P1"),("dali","P1"),("lijiang","P2"),("dali","P2"),("kathmandu","P1"),("dharamshala","P2"),("paro","P1")]),
 ("Wine, monasteries and mountains: the Caucasus", "Only late May is warm enough, and stations record more rainy days then than at Easter. Yerevan is the driest of the three.", [("yerevan","P3"),("tbilisi","P3"),("kakheti","P3")]),
 ("Cherry blossom, food and temples: Japan", "A private forecast puts full bloom at 27 March in Tokyo and 1 April in Kyoto. It is cool, and about one day in three is wet. Avoid Golden Week (29 April–5 May).", [("tokyo","P1"),("kyoto","P1"),("tokyo","P3"),("kyoto","P3")]),
 ("Safari", "South Africa is cool and dry in April and May, with cold early mornings. Kruger is a malaria area. Pilanesberg is described as malaria-free by safari operators, not by an official source seen here. Waterberg is sold as malaria-free, but CDC recommends tablets there. Kabini and Ranthambore are the Indian options, both hot.", [("waterberg","P2"),("pilanesberg","P2"),("kruger","P2"),("waterberg","P3"),("pilanesberg","P3"),("kruger","P3"),("kabini","P1"),("ranthambore","P1")]),
 ("Silk Road cities", "Samarkand is warm in late May, but its Melbourne journey is borderline. Bukhara and Khiva fail the Melbourne limit outright.", [("samarkand","P2"),("samarkand","P3")]),
]
t.append("## Track 2: a different kind of holiday\n\nThe same tables, grouped by type of trip. Some rows pass Track 1 and are included because they belong on the same route.\n\n")
for title, text, keys in TH:
    t.append(f"### {title}\n\n{text}\n\n" + HEAD.replace("| Place |", "| Place | Period "+"|").replace("|---|", "|---|---|", 1))
    for k in keys:
        o = BY[k]
        miss = o["why"].replace("_", " ").replace("BORDERLINE", "borderline").replace("FAIL", "fail") or ("borderline travel" if o["travel"] == "BORDERLINE" else "passes")
        r = row(o, miss); a, b = r[2:].split(" | ", 1)
        t.append(f"| {a} | {p_short} | {b}" if (p_short := {"P1": "Easter", "P2": "Late Apr", "P3": "Late May"}[k[1]]) else "")
    t.append("\n")
WET = [("srilanka_hills","P1"),("munnar","P2"),("dalat","P1"),("shanghai","P1"),("istanbul","P1"),("seoul","P1"),("almaty","P3"),("pokhara","P2")]
t.append("### Checked and not worth pursuing in these periods\n\nToo wet, too cold or too grey for any of the trip types above.\n\n" + HEAD.replace("| Place |", "| Place | Period |").replace("|---|", "|---|---|", 1))
for k in WET:
    a, b = row(BY[k], BY[k]["why"].replace("_", " ").replace("BORDERLINE", "borderline").replace("FAIL", "fail"))[2:].split(" | ", 1)
    t.append(f"| {a} | " + {"P1": "Easter", "P2": "Late Apr", "P3": "Late May"}[k[1]] + f" | {b}")
t.append("\n## New places that failed on travel\n\n| Place | Reason |\n|---|---|\n")
for c in C2:
    o = BY[(c[0], "P1")]
    if o["travel"] == "FAIL": t.append(f"| {o['destination']}, {o['country']} | {o['why'].replace('travel: ', '')} |\n")
t.append("""
## Warnings

- **Government advice.** Oman, Jordan, the UAE, Qatar, Egypt's tourist areas, Turkey, Cyprus, India, Nepal, Sri Lanka, China, South Africa, Armenia and Azerbaijan are at Smartraveller Level 2, "exercise a high degree of caution". Greece, Japan, Bhutan, South Korea, Georgia, Uzbekistan and Kazakhstan are at Level 1. Smartraveller blocks direct access, so levels come from search summaries of its pages. Recheck before booking.
- **Rishikesh.** Haridwar, 25 km away, hosts the Ardh Kumbh Mela from 14 January to 20 April 2027, with a major bathing day on 14 April. Expect very large crowds and road restrictions at Easter.
- **Beijing in late May** meets the average air-quality limit but has peaks above it on most days.
- **Forest-fire smoke** is possible in northern India and Nepal from March to May. Rajasthan has pre-monsoon dust storms from March.
- **Constructed journeys.** Many journeys join two separately published flights and may not be sold as one ticket. The CSV marks which.
- **Flight schedules are for December 2026.** Spring 2027 timetables may differ.

## Extra sources for this round

- Rose harvest: https://www.zawya.com/en/business/travel-and-tourism/spring-rose-season-boosts-tourism-in-adakhiliyah-oman-si9qn8wj ; https://www.anantara.com/jabal-akhdar/experiences/rose-water-of-al-jabal-al-akhdar
- Cherry blossom forecast: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/17/cherry-blossoms-expected-to-bloom-earlier-across-japan-in-2027-tokyo-to-kick-off-season-on-march-19
- Golden Week: https://www.nippon.com/en/japan-data/h02794/
- Holi 2027: https://www.officeholidays.com/countries/india/2027
- Ardh Kumbh Mela: https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/ ; https://www.outlooktraveller.com/News/planning-a-trip-to-haridwar-kumbh-mela-2027-heres-everything-to-know
- Cape harvest: https://www.afar.com/travel-tips/the-essential-guide-to-the-cape-winelands ; https://www.scottdunn.com/sg/south-africa/guides/wine-regions
- Yunnan seasons: https://www.chinahighlights.com/lijiang/weather/may.htm
- Waterberg malaria: https://wwwnc.cdc.gov/travel/yellowbook/2024/itineraries/south-africa ; https://archive.cdc.gov/www_cdc_gov/malaria/new_info/2018/South_Africa_2018.html
- Malaria-free reserves (operators): https://www.discoverafrica.com/safaris/malaria-free-safaris/ ; https://africageographic.com/stories/the-best-malaria-free-safari-destinations/
- Uttarakhand fires: https://www.devdiscourse.com/article/headlines/3889652-uttarakhand-forest-fires-affect-144-hectares-since-feb-hoteliers-fear-losses-ahead-of-peak-season
- Everything else: per-row source columns in `screen_results_round2.csv`.
""")
open("../screen_report_round2.md", "w").write("".join(t))
X = ["round2_verdict", "round2_rule_used", "round2_reason", "round2_station_verdict"]
cols = list(csv.reader(open("../screen_results_r2.csv")))[0]
with open("../screen_results_round2.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(X + [{"overall": "original_rules_overall", "failed_at": "original_rules_failed_at", "fail_reason": "original_rules_fail_reason"}.get(c, c) for c in cols])
    for r in csv.DictReader(open("../screen_results_r2.csv")):
        o = BY[(r["id"], r["period"])]
        w.writerow([o["verdict"], {"hot-dry": "hotter-but-dry rule", "original": "original rule"}.get(o.get("route"), ""), o["why"], o.get("station_verdict") or ""] + [r[c] for c in cols])
