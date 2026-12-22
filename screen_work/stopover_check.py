"""For each priced place: the fastest outbound journey found whose every stopover is 3 hours or less. Uses saved FlightAware timetables; return flights are not covered."""
import os, json
os.environ.update(SCREEN_EXTRA="2", SCREEN_LON_LIMIT_H="16", SCREEN_MEL_PASS_H="25", SCREEN_MEL_MAX_H="26")
import travel_final as T
from price_places import load
cands = {c[0]: c for c in T.C}
out = {}
for i in sorted({r["id"] for r in load()}):
    row = next(r for r in load() if r["id"] == i); out[i] = {}
    for s, col in (("LON", "london"), ("MEL", "melbourne")):
        o = T.options(cands[i], s) if i in cands else []
        ok = [x for x in o if max(x["layovers"] or [0]) <= 180]
        pick = lambda x: dict(route=x["route"], flights=x["flights"], layovers_h=[round(l / 60, 1) for l in x["layovers"]], total_h=round(x["total_min"] / 60, 1), kind=x["kind"], src=x["src"]) if x else None
        out[i][s] = dict(n=len(o), sheet_total=row[col + "_total_h"], sheet_route=row[col + "_routing"][:40], fastest=pick(o[0]) if o else None, within3h=pick(ok[0]) if ok else None)
json.dump(out, open("stopover_check.json", "w"), indent=1)
if __name__ == "__main__":
    lim = {"LON": 17, "MEL": 26}
    for i, v in out.items():
        for s, x in v.items():
            f, w = x["fastest"], x["within3h"]
            flag = "" if f and abs(f["total_h"] - float(x["sheet_total"])) < 0.11 else f"  !! sheet {x['sheet_total']}"
            if not w or w["total_h"] > lim[s] or w["route"] != f["route"] or flag: print(i, s, x["n"], "| fastest", f and (f["route"], f["layovers_h"], f["total_h"]), "| within 3h", w and (w["route"], w["layovers_h"], w["total_h"], w["kind"]), flag)
