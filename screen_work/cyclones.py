"""Count tropical storms (>=34 kt) passing within 300 km of each candidate during each period, 1981-2025 (IBTrACS v04r01)."""
import csv, math, json, glob
from candidates import C
PER = {"P1": ((3,21),(4,4)), "P2": ((4,17),(4,30)), "P3": ((5,18),(5,31))}
R = 300
def hav(a, b, c, d):
    p = math.pi / 180
    x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(x))
def inper(m, d, per):
    (m1, d1), (m2, d2) = PER[per]
    return (m, d) >= (m1, d1) and (m, d) <= (m2, d2)
fixes = []
for f in glob.glob("ibtracs/ibtracs.*.list.v04r01.csv"):
    with open(f, newline="") as fh:
        r = csv.reader(fh); h = next(r); next(r)
        ix = {k: h.index(k) for k in ("SID", "ISO_TIME", "LAT", "LON", "WMO_WIND", "USA_WIND", "NAME", "TRACK_TYPE")}
        for row in r:
            t = row[ix["ISO_TIME"]]; y, m, d = int(t[:4]), int(t[5:7]), int(t[8:10])
            if y < 1981 or y > 2025 or m < 3 or m > 5: continue
            if row[ix["TRACK_TYPE"]] != "main": continue
            w = [float(row[ix[k]]) for k in ("USA_WIND", "WMO_WIND") if row[ix[k]].strip()]
            if not w or max(w) < 34: continue
            fixes.append((row[ix["SID"]], row[ix["NAME"]], y, m, d, float(row[ix["LAT"]]), float(row[ix["LON"]]), max(w)))
print(len(fixes), "fixes >=34kt in Mar-May 1981-2025")
out = {}
for c in C:
    lat, lon = c[4], c[5]
    out[c[0]] = {}
    for p in PER:
        storms = {}
        for sid, name, y, m, d, la, lo, w in fixes:
            if inper(m, d, p) and hav(lat, lon, la, lo) <= R:
                s = storms.setdefault(sid, dict(name=name, year=y, maxw=0)); s["maxw"] = max(s["maxw"], w)
        out[c[0]][p] = dict(n_storms=len(storms), n_years=len({s["year"] for s in storms.values()}),
                            storms=[f'{s["name"]} {s["year"]} ({int(s["maxw"])} kt)' for s in storms.values()])
json.dump(out, open("cyclones.json", "w"), indent=1)
for k, v in out.items():
    if any(v[p]["n_storms"] for p in PER): print(k, {p: (v[p]["n_storms"], v[p]["storms"]) for p in PER})
