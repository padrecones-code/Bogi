import json, os, datetime as dt
from functools import lru_cache
from candidates import C
from fa_parse import parse
from make_pairs2 import HUBS
MCT = 90
@lru_cache(None)
def its(o, d):
    f = f"fa_cache/{o}-{d}.html"
    if not os.path.exists(f): return ()
    fetched, lst = parse(f)
    return tuple(json.dumps(x) for x in lst)
def L(o, d): return [json.loads(x) for x in its(o, d)]
def tod(iso):
    t = dt.datetime.fromisoformat(iso); return t.hour * 60 + t.minute
def chain(origins, hubs, dest):
    best = None
    for o in origins:
        for h in hubs:
            A = L(o, h); B = L(h, dest)
            if not A or not B: continue
            # keep only the fastest itinerary per departure time-of-day for B
            A = [a for a in A if None not in a["via"]]; B = [b for b in B if None not in b["via"]]
            for a in A:
                at = tod(a["arr_utc"])
                for b in B:
                    w = (tod(b["dep_utc"]) - at) % 1440
                    if w < MCT: w += 1440
                    tot = a["minutes"] + w + b["minutes"]
                    if best is None or tot < best["minutes"]:
                        best = dict(minutes=tot, orig=o, dest=dest, hub=h, wait=w, legA=a, legB=b,
                                    route="-".join([a["orig"]] + a["via"] + [h] + b["via"] + [dest]),
                                    flights=a["flights"] + b["flights"], airlines=sorted(set(a["airlines"] + b["airlines"])))
    return best
if __name__ == "__main__":
    out = {}
    for cid, s in json.load(open("chain_needed.json")):
        c = [x for x in C if x[0] == cid][0]
        origins = ["LHR", "LGW"] if s == "LON" else ["MEL"]
        hubs = [h for h in HUBS[c[3]] if h not in c[7]]
        res = [chain(origins, hubs, a) for a in c[7]]
        res = [r for r in res if r]
        out[f"{cid}|{s}"] = sorted(res, key=lambda r: r["minutes"])
        b = out[f"{cid}|{s}"][0] if res else None
        print(cid, s, (b["route"], round(b["minutes"] / 60, 1), b["wait"]) if b else None)
    json.dump(out, open("travel_phase2.json", "w"), indent=0)
