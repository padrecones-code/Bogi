import json, os
from candidates import C
from fa_parse import best
LON = ["LHR","LGW","STN","LTN"]
res = {}
for c in C:
    for side, origins in (("LON", LON), ("MEL", ["MEL"])):
        opts = []
        for o in origins:
            for a in c[7]:
                f = f"fa_cache/{o}-{a}.html"
                if not os.path.exists(f): continue
                fetched, b, n = best(f)
                if b: opts.append(dict(b, n_itins=n, fetched=str(fetched), arr_airport=a))
        res[f"{c[0]}|{side}"] = sorted(opts, key=lambda x: x["minutes"])
json.dump(res, open("travel_phase1.json", "w"), indent=0)
miss = [k for k, v in res.items() if not v]
print(len(miss), "unresolved:", miss)
