import json, airportsdata, os
from candidates import C
AP = airportsdata.load('IATA')
HUBS = {
 "Gulf & Middle East": "DXB DOH AUH IST CAI AMM MCT BAH JED RUH".split(),
 "Egypt": "CAI DXB DOH AUH IST AMM JED".split(),
 "Eastern Mediterranean": "ATH IST SAW DXB DOH AUH LCA FCO".split(),
 "North-west Africa & Atlantic": "MAD LIS BCN CMN CDG DXB DOH IST TUN ORY".split(),
 "East & Southern Africa": "NBO ADD JNB DAR DXB DOH AUH KGL CPT LUN WDH IST".split(),
 "Indian Ocean islands": "DXB DOH AUH JNB NBO MLE MRU SEZ CMB KUL SIN PER CDG ADD".split(),
 "South Asia": "DEL BOM BLR MAA CCU CMB DXB DOH SIN KUL BKK KTM".split(),
 "South-East Asia": "SIN KUL BKK HKG MNL SGN HAN CGK DPS CEB DMK".split(),
 "East Asia": "HKG TPE ICN HND NRT SIN PVG CAN OKA KIX".split(),
 "Americas": "LAX SFO DFW IAH MIA ATL JFK MEX HNL PHX".split(),
 "Australasia & Pacific": [],
 "Central Asia & Caucasus": "IST DXB DOH AUH DEL TAS ALA URC PEK CAN ICN KUL BKK".split(),
}
r = json.load(open('travel_phase1.json')); osrm = json.load(open('osrm.json'))
LIM = {"LON": 16*60, "MEL": 22*60}
need = []
for c in C:
    for s in ("LON", "MEL"):
        v = r[f"{c[0]}|{s}"]
        if (not v) or v[0]["minutes"] > LIM[s] - 180:
            need.append((c, s))
pairs = set()
for c, s in need:
    hubs = [h for h in HUBS[c[3]] if h not in c[7]]
    for a in c[7]:
        for h in hubs:
            pairs.add((h, a))
            for o in (["LHR", "LGW"] if s == "LON" else ["MEL"]):
                pairs.add((o, h))
todo = [(o, d) for o, d in sorted(pairs) if not os.path.exists(f"fa_cache/{o}-{d}.html")]
with open('pairs_phase2.txt', 'w') as f:
    for o, d in todo:
        f.write(f"{AP[o]['icao']} {AP[d]['icao']} {o}-{d}\n")
json.dump([[c[0], s] for c, s in need], open('chain_needed.json', 'w'))
print(len(need), 'candidate-sides need chaining;', len(pairs), 'pairs,', len(todo), 'to fetch')
