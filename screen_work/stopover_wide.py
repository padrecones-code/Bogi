"""Wider search for the eight places: join any two saved FlightAware searches (origin-hub, hub-destination) with a 90-180 minute wait, every stopover 3 h or less."""
import os, json, datetime as dt, concurrent.futures as cf, re, sys
from fa_parse import parse
from travel_final import lay_min
DEST = {"hurghada": ("MEL", ["HRG"], 0.2), "chobe": ("MEL", ["BBK"], 0.2), "vicfalls": ("MEL", ["VFA"], 0.4), "vilanculos": ("MEL", ["VNX"], 0.2), "bandhavgarh": ("MEL", ["JLR"], 2.4), "tunis": ("MEL", ["TUN"], 0.3), "serengeti": ("LON", ["JRO"], 3.7), "tarangire": ("LON", ["JRO"], 3.4)}
ORIG = {"MEL": ["MEL"], "LON": ["LHR", "LGW", "STN", "LON", "LTN", "LCY"]}
files = [f[:-5] for f in os.listdir("fa_cache") if f.endswith(".html")]
def load(f):
    try: return f, [x for x in parse(f"fa_cache/{f}.html")[1] if None not in x["via"] and max([lay_min(l) for l in x["layovers"]] or [0]) <= 180]
    except Exception as e: return f, []
dests = {d for v in DEST.values() for d in v[1]}; origs = {o for v in ORIG.values() for o in v}
need = [f for f in files if f.split("-")[0] in origs or f.split("-")[1] in dests]
if __name__ == "__main__":
    with cf.ProcessPoolExecutor() as ex: D = dict(ex.map(load, need, chunksize=8))
    tod = lambda s: (lambda t: t.hour * 60 + t.minute)(dt.datetime.fromisoformat(s))
    for name, (side, ds, tr) in DEST.items():
        res = []
        for f, L in D.items():
            o, d = f.split("-")[:2]
            if o in ORIG[side] and d in ds: res += [(x["minutes"], "-".join([x["orig"]] + x["via"] + [x["dest"]]), [lay_min(l) for l in x["layovers"]], x["flights"], "published") for x in L]
        hubs = [f.split("-")[0] for f in D if f.split("-")[1] in ds]
        for h in hubs:
            for o in ORIG[side]:
                for a in D.get(f"{o}-{h}", []):
                    for d in ds:
                        for b in D.get(f"{h}-{d}", []):
                            if b["orig"] != a["dest"]: continue
                            w = (tod(b["dep_utc"]) - tod(a["arr_utc"])) % 1440
                            if 90 <= w <= 180: res.append((a["minutes"] + w + b["minutes"], "-".join([a["orig"]] + a["via"] + [h] + b["via"] + [d]), [lay_min(l) for l in a["layovers"]] + [w] + [lay_min(l) for l in b["layovers"]], a["flights"] + b["flights"], "constructed"))
        res.sort(key=lambda x: x[0]); print(f"{name}: hubs with saved onward flights: {sorted(set(hubs))}; {len(res)} compliant"); seen = set()
        for r in res:
            if r[1] in seen: continue
            seen.add(r[1]); print("    %.1f h door to door" % (r[0] / 60 + tr), r[1], [round(x / 60, 1) for x in r[2]], r[3], r[4])
            if len(seen) == 4: break
