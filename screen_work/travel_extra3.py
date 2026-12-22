"""Third-round travel: published itineraries, one-hub chains, and two-hub chains via a Gulf/Asian hub plus a European one.
Writes travel_phase3.json, which travel_final.py reads only when SCREEN_EXTRA=2, so earlier rounds are unaffected."""
import os, json
assert not os.environ.get("SCREEN_EXTRA")
from functools import lru_cache
from candidates import C as C1
from candidates_extra import C2, C3
from fa_parse import best
from travel2 import chain, L, tod, MCT
FAR = "DXB DOH AUH IST SIN HKG".split()
EUR = "FCO ATH MAD BCN CDG FRA MUC LHR IST".split()
ASIA = "HND ICN HKG SIN TPE PVG KIX".split()
def join(a, h, b):
    w = (tod(b["dep_utc"]) - tod(a["arr_utc"])) % 1440
    if w < MCT: w += 1440
    return a["minutes"] + w + b["minutes"], w
@lru_cache(None)
def legs(o, d):
    return [x for x in L(o, d) if None not in x["via"]]
@lru_cache(None)
def far_to_eur(o, e):
    """journeys o -> far hub -> e, fastest per arrival time, shaped like a published itinerary"""
    out = {}
    for x in legs(o, e): out[x["arr_utc"][11:16]] = x
    for g in FAR:
        if g in (o, e): continue
        for a in legs(o, g):
            for b in legs(g, e):
                t, w = join(a, g, b); k = b["arr_utc"][11:16]
                if k not in out or t < out[k]["minutes"]:
                    out[k] = dict(orig=a["orig"], dest=e, minutes=t, arr_utc=b["arr_utc"], dep_utc=a["dep_utc"], via=a["via"] + [g] + b["via"],
                                  layovers=a["layovers"] + [f"{w // 60} hours {w % 60} minutes"] + b["layovers"], flights=a["flights"] + b["flights"], airlines=a["airlines"] + b["airlines"])
    return list(out.values())
def two_hub(o, dest):
    bst = None
    for e in EUR:
        if e == dest: continue
        for a in far_to_eur(o, e):
            for b in legs(e, dest):
                t, w = join(a, e, b)
                if bst is None or t < bst["minutes"]:
                    bst = dict(minutes=t, orig=o, dest=dest, hub=e, wait=w, legA=a, legB=b, route="-".join([a["orig"]] + a["via"] + [e] + b["via"] + [dest]),
                               flights=a["flights"] + b["flights"], airlines=sorted(set(a["airlines"] + b["airlines"])), fetched="2026-12-22")
    return bst
if __name__ == "__main__":
    out = {"published": {}, "chained": {}}
    ids3 = {c[0] for c in C3}
    for c in C1 + C2 + C3:
        if c[3] not in ("Eastern Mediterranean", "North-west Africa & Atlantic") and c[0] not in ids3: continue
        for side, origins in (("LON", ["LHR", "LGW", "STN", "LTN"]), ("MEL", ["MEL"])):
            k = f"{c[0]}|{side}"; res = []
            if c[0] in ids3:
                pub = []
                for o in origins:
                    for a in c[7]:
                        f = f"fa_cache/{o}-{a}.html"
                        if not os.path.exists(f): continue
                        fetched, b, n = best(f)
                        if b: pub.append(dict(b, n_itins=n, fetched=str(fetched), arr_airport=a))
                out["published"][k] = sorted(pub, key=lambda x: x["minutes"])
            elif side == "LON": continue
            hubs = ASIA if c[3] == "East Asia" else FAR + EUR
            for a in c[7]:
                r = chain([o for o in origins if o in ("LHR", "LGW", "MEL")], [h for h in hubs if h not in (a, "LHR") or side == "MEL" and h != a], a)
                if r: res.append(dict(r, fetched="2026-12-22"))
                if side == "MEL" and c[3] != "East Asia":
                    r = two_hub("MEL", a)
                    if r: res.append(r)
            out["chained"][k] = sorted(res, key=lambda r: r["minutes"])
    json.dump(out, open("travel_phase3.json", "w"), indent=0)
    print("travel3 done", len(out["chained"]))
