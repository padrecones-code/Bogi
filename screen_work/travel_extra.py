"""Travel times for the second-round candidates: published itineraries plus hub-chained ones (same rules as travel1/travel2)."""
import os, json
# SCREEN_EXTRA must be unset here: make_pairs2 (via travel2) runs on import and only knows the first-round list
assert not os.environ.get("SCREEN_EXTRA")
from candidates_extra import C2
from fa_parse import best
from travel2 import chain
H = json.load(open("hubs_extra.json"))
p1 = json.load(open("travel_phase1.json")); p2 = json.load(open("travel_phase2.json"))
for c in C2:
    for side, origins in (("LON", ["LHR", "LGW", "STN", "LTN"]), ("MEL", ["MEL"])):
        opts = []
        for o in origins:
            for a in c[7]:
                f = f"fa_cache/{o}-{a}.html"
                if not os.path.exists(f): continue
                fetched, b, n = best(f)
                if b: opts.append(dict(b, n_itins=n, fetched=str(fetched), arr_airport=a))
        p1[f"{c[0]}|{side}"] = sorted(opts, key=lambda x: x["minutes"])
        hubs = [h for h in H[c[3]].split() if h not in c[7]]
        res = [dict(r, fetched="2026-12-22") for r in (chain([o for o in origins if o in ("LHR", "LGW", "MEL")], hubs, a) for a in c[7]) if r]
        p2[f"{c[0]}|{side}"] = sorted(res, key=lambda r: r["minutes"])
json.dump(p1, open("travel_phase1.json", "w"), indent=0); json.dump(p2, open("travel_phase2.json", "w"), indent=0)
import travel_final as T
for c in C2:
    out = []
    for side in ("LON", "MEL"):
        b, st = T.best(c, side)
        out.append(f"{side} {b['total_min']/60:.1f} {st} {b['route']} {b['kind']}" if b else f"{side} none")
    print(c[0], "|", " | ".join(out))
