"""Writes ../screen_report_26h.md and ../screen_results_26h.csv (25-26 h Melbourne limit) from round2_26h.json and rows_26h.json."""
import csv, json
O = json.load(open("round2_26h.json")); OLD = {(o["id"], o["period"]): o for o in json.load(open("round2.json"))}
BY = {(o["id"], o["period"]): o for o in O}
from candidates_extra import C2, C3
NEW = {c[0] for c in C3} | {i for (i, p), o in OLD.items() if o["travel"] == "FAIL"}  # out of reach, or not checked, at the 22 h limit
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
    if o["station_verdict"] == "BORDERLINE" and o["verdict"] == "PASS": f.append("borderline on station data")
    if o["station_verdict"] is None: f.append("no station table")
    if o["heat_index"] > 34: f.append("heat index over 34")
    if isinstance(o["aqi_days"], (int, float)) and o["aqi_days"] >= 20: f.append(f"AQI peaks above 150 on {o['aqi_days']}% of days")
    if str(o["malaria"]).startswith(("HIGH", "DISPUTED")) or "HIGH" in str(o["malaria"])[:12]: f.append("malaria area")
    if o["id"] in NEW: f.append("**new at this limit**")
    if o["route"] == "original": f.append("meets the original temperature rule")
    return "; ".join(f)
t = ["""# Holiday destination screen, 2027: up to 26 hours from Melbourne

Research only: no bookings, no prices, no ranking. Prepared 22 December 2026. It updates `screen_report_round2.md`; methods and sources are the same unless stated here.

## What changed

- **The Melbourne limit is now 26 hours door to door.** Up to 25 h passes, 25–26 h is borderline, and over 26 h fails. It was 22 h, with 21–23 h borderline. London is unchanged at 16 h, with 15–17 h borderline.
- **24 places were added**, so 219 have now been checked: 21 around the Mediterranean, southern Europe and Tunisia, and three in rural Japan.
- The other round-two rules still apply: no North or South America, Hawaii or Caribbean; average highs up to 36 °C if the dew point is 18 °C or lower; and a second track of cooler trips.

## How to read the tables

- "ERA5 / station" gives the 2006–2025 reanalysis average for the exact dates, then the nearest weather station's long-term normals interpolated to those dates.
- **The verdict uses ERA5. On coasts and islands and in hills, trust the station more.** On Rhodes, Kos, Corfu, Malta and Sicily ERA5 reads about 2–5 °C cooler than the station, probably because its grid square is partly sea. At Heraklion and Athens it reads over 2 °C warmer. Places where the station gives a better verdict are listed in their own section.
- ERA5 overstates sunshine compared with stations, by about 1.5–3 h a day in dry places and more in cloudy ones. It also overcounts light rain in mountains.
- Jebel Akhdar is judged on its station at Saiq. Wadi Rum has no usable station.
- The heat index is reported but not enforced for places using the hotter-but-dry rule.
- Travel times are accurate to perhaps half an hour at best, so treat anything within that of a limit as undecided.

"""]
t.append("## Track 1: warm to hot, and dry\n\n")
for p in P:
    L = [o for o in O if o["period"] == p and o["verdict"] in ("PASS", "BORDERLINE")]
    t.append(f"### {P[p]}\n\n")
    for v in ("PASS", "BORDERLINE"):
        S = sorted([o for o in L if o["verdict"] == v], key=lambda o: o["destination"])
        t.append(f"**{v.capitalize()} ({len(S)})**\n\n" + HEAD + "".join(row(o, flags(o)) for o in S) + "\n")
TH = [
 ("Hill towns, ruins and coast by car: Greece and Cyprus", "Late May is the only one of the three periods that is warm enough. Crete, the Peloponnese, Athens and Cyprus pass, and the Mani is borderline. The stations at Heraklion and Athens read about 25.5 °C, just under the 26 °C line. Late April is the cooler version.", [("heraklion","P3"),("chania","P3"),("nafplio","P3"),("mani","P3"),("athens","P3"),("rhodes","P3"),("kefalonia","P3"),("limassol","P3"),("heraklion","P2"),("nafplio","P2")]),
 ("Hill towns, food and wild beaches: Italy", "Most of Italy is now in reach, but only late May comes close on temperature. Rome passes on station data; Sicily and Sardinia are borderline on it. Puglia and the coast near Vasto are still just over 26 h.", [("rome","P3"),("sicily","P3"),("sardinia","P3"),("amalfi","P3"),("tuscany","P3"),("abruzzo","P3"),("rome","P2"),("sicily","P2")]),
 ("Old cities, white villages and mountains: southern Spain and Portugal", "In late May, Seville and Granada pass on climate and are borderline only because of the 25.6–25.7 h journey from Melbourne. Ronda is cooler, and Evora's station reads about 3 °C below ERA5. Seville in late April is close on station data.", [("seville","P3"),("granada","P3"),("ronda","P3"),("alentejo","P3"),("seville","P2"),("granada","P2")]),
 ("Coast and mountains by car: Croatia and Montenegro", "In reach but borderline from Melbourne. Late May is about 25 °C on station data, with rain on about three days in ten. Dubrovnik itself is over the limit at 27.6 h.", [("split","P3"),("montenegro","P3")]),
 ("Mountains, desert and coast by car: Oman", "Base near Nizwa, go up to the Jebel Akhdar plateau, sleep in the Wahiba dunes, finish on the coast. The plateau is far cooler than the lowlands. The rose harvest runs from March to early May and peaks in April. By late April the desert is too hot and Muscat is just over the limit.", [("jebelakhdar","P1"),("nizwa","P1"),("wahiba","P1"),("muscat","P1"),("jebelakhdar","P2"),("nizwa","P2"),("muscat","P2")]),
 ("Ruins, canyon walks and desert camps: Jordan", "Petra is cool and very dry at Easter and in late April, with cold nights. The Dead Sea and Wadi Rum are warm in the same fortnight. The FCDO calls the wider region deeply unpredictable.", [("petra","P1"),("petra","P2"),("wadirum","P2"),("deadsea_jo","P2"),("petra","P3"),("wadirum","P3")]),
 ("Coast and inland Turkey", "Antalya passes in late May and Bodrum is borderline. Cappadocia is now in reach but is cool, and its rain counts are high in all three periods.", [("antalya","P3"),("bodrum","P3"),("cappadocia","P3")]),
 ("Safari and the falls", "Victoria Falls and Chobe are now in reach and are dry in April and May, with cool nights. The Masai Mara and Serengeti work only in late May. All of these are malaria areas where CDC recommends tablets, as is Kruger. Pilanesberg is described as malaria-free by safari operators, not by an official source seen here. Waterberg is sold as malaria-free, but CDC recommends tablets there.", [("vicfalls","P2"),("vicfalls","P3"),("chobe","P2"),("chobe","P3"),("mara","P3"),("serengeti","P3"),("waterberg","P2"),("pilanesberg","P2"),("kruger","P2"),("waterberg","P3"),("pilanesberg","P3"),("kruger","P3")]),
 ("Small towns, food and hot springs: rural Japan", "It misses on rain (about one day in three), on sunshine and, before late May, on temperature. Late May has the best temperatures. Easter should catch the cherry blossom. Avoid Golden Week (29 April–5 May). The Inland Sea and Kyushu are 16.7 h from London, which is borderline; Takayama is over at 17.6 h.", [("setouchi","P1"),("setouchi","P3"),("kyushu","P1"),("kyushu","P3"),("tokyo","P1"),("tokyo","P3"),("kyoto","P1"),("kyoto","P3")]),
 ("Wine country and coast: the Cape", "Easter is the only one of the three periods that works; it turns cool and wet later. Harvest is usually over by late March. Cape Town Easter highs miss the original limit by about 1–1.5 °C.", [("capetown","P1"),("winelands","P1"),("capetown","P2"),("winelands","P2")]),
 ("Palaces, lakes and a hill station: southern Rajasthan", "Udaipur and Jodhpur are hot and very dry at Easter; Mount Abu is several degrees cooler. Holi is about 22 March 2027. CDC recommends malaria tablets for India below 2,000 m.", [("udaipur","P1"),("mountabu","P1"),("jodhpur","P1"),("mountabu","P2")]),
 ("Highland walking and old towns: Yunnan and the Himalaya", "Lijiang and Dali are mild and fairly sunny in spring, before rain builds in May. Kathmandu has smoke from forest fires in this season. Bhutan is cooler and showery.", [("lijiang","P1"),("dali","P1"),("lijiang","P2"),("dali","P2"),("kathmandu","P1"),("dharamshala","P2"),("paro","P1")]),
 ("Wine, monasteries and mountains: the Caucasus", "Only late May is warm enough, and stations record more rainy days then than at Easter. Yerevan is the driest of the three.", [("yerevan","P3"),("tbilisi","P3"),("kakheti","P3")]),
 ("Silk Road cities", "Samarkand now passes in late May, but its station counts rain on about 30% of days. Bukhara and Khiva are still over 26 h from Melbourne.", [("samarkand","P2"),("samarkand","P3")]),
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
WET = [("zanzibar","P2"),("rwanda","P3"),("srilanka_hills","P1"),("dalat","P1"),("shanghai","P1"),("istanbul","P1"),("seoul","P1"),("almaty","P3"),("pokhara","P2")]
t.append("## Where the weather station gives a better verdict\n\nThese fail on ERA5 but pass, or are borderline, on the nearest station. The station column is the one to trust on coasts and in hills.\n\n" + HEAD.replace("| Place |", "| Place | Period | Station verdict |").replace("|---|", "|---|---|---|", 1))
for o in sorted([o for o in O if o["verdict"] == "FAIL" and o.get("station_verdict") in ("PASS", "BORDERLINE")], key=lambda o: (o["period"], o["destination"])):
    a, b = row(o, "ERA5: " + o["why"].replace("_", " ").replace("BORDERLINE", "borderline").replace("FAIL", "fail"))[2:].split(" | ", 1)
    t.append(f"| {a} | " + {"P1": "Easter", "P2": "Late Apr", "P3": "Late May"}[o["period"]] + f" | {o['station_verdict'].capitalize()} | {b}")
t.append("\n")
t.append("### Checked and not worth pursuing in these periods\n\nToo wet, too cold or too grey for any of the trip types above.\n\n" + HEAD.replace("| Place |", "| Place | Period |").replace("|---|", "|---|---|", 1))
for k in WET:
    a, b = row(BY[k], BY[k]["why"].replace("_", " ").replace("BORDERLINE", "borderline").replace("FAIL", "fail"))[2:].split(" | ", 1)
    t.append(f"| {a} | " + {"P1": "Easter", "P2": "Late Apr", "P3": "Late May"}[k[1]] + f" | {b}")
t.append("\n## Failed on travel\n\nEverywhere outside the Americas that is over a travel limit. Valencia, Fethiye, Mallorca and Vasto miss by about 0.2 h or less, which is within the error of these estimates.\n\n| Place | London h | Melbourne h | Reason |\n|---|---|---|---|\n")
for o in sorted([o for o in O if o["period"] == "P1" and o["travel"] == "FAIL" and o["verdict"] != "EXCLUDED"], key=lambda o: o["destination"]):
    t.append(f"| {o['destination']}, {o['country']} | {n(o['london_h'])} | {n(o['melbourne_h'])} | {o['why'].replace('travel: ', '')} |\n")
t.append("""
## Warnings

- **Government advice.** Oman, Jordan, the UAE, Qatar, Egypt's tourist areas, Turkey, Cyprus, India, Nepal, Sri Lanka, China, South Africa, Armenia, Azerbaijan, Tunisia, Kenya, Tanzania, Zimbabwe and Mozambique are at Smartraveller Level 2, "exercise a high degree of caution". Greece, Italy, Spain, Portugal, Malta, Croatia, Montenegro, Botswana, Japan, Bhutan, South Korea, Georgia, Uzbekistan and Kazakhstan are at Level 1. Smartraveller blocks direct access, so levels come from search summaries of its pages. Recheck before booking.
- **Rishikesh.** Haridwar, 25 km away, hosts the Ardh Kumbh Mela from 14 January to 20 April 2027, with a major bathing day on 14 April. Expect very large crowds and road restrictions at Easter.
- **Beijing in late May** meets the average air-quality limit but has peaks above it on most days.
- **Forest-fire smoke** is possible in northern India and Nepal from March to May. Rajasthan has pre-monsoon dust storms from March.
- **Constructed journeys.** Many journeys join two separately published flights and may not be sold as one ticket. The CSV marks which.
- **Flight schedules are for December 2026.** Spring 2027 timetables may differ. Any route that runs only in summer is missing, so some journeys could be shorter than shown.
- **Malaria status for Montenegro: no data.** The CDC entry was not seen.
- **Dust, haze and wet seasons were not researched separately** for the 24 places added in this version.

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
- Everything else: per-row source columns in `screen_results_26h.csv`.
""")
open("../screen_report_26h.md", "w").write("".join(t))
X = ["round2_verdict", "round2_rule_used", "round2_reason", "round2_station_verdict"]
cols = list(csv.reader(open("../screen_results_26h_raw.csv")))[0]
with open("../screen_results_26h.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(X + [{"overall": "original_rules_overall", "failed_at": "original_rules_failed_at", "fail_reason": "original_rules_fail_reason"}.get(c, c) for c in cols])
    for r in csv.DictReader(open("../screen_results_26h_raw.csv")):
        o = BY[(r["id"], r["period"])]
        w.writerow([o["verdict"], {"hot-dry": "hotter-but-dry rule", "original": "original rule"}.get(o.get("route"), ""), o["why"], o.get("station_verdict") or ""] + [r[c] for c in cols])
