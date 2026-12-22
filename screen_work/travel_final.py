import json, re, os
from candidates import C
OSRM = json.load(open("osrm.json"))
TR = {t["tag"]: t for t in json.load(open("transfers.json"))}
P1 = json.load(open("travel_phase1.json"))
P2 = json.load(open("travel_phase2.json")) if os.path.exists("travel_phase2.json") else {}
import os as _os
if _os.environ.get("SCREEN_EXTRA") == "2":
    _P3 = json.load(open("travel_phase3.json")); P1.update(_P3["published"])
    for _k, _v in _P3["chained"].items(): P2[_k] = sorted(P2.get(_k, []) + _v, key=lambda r: r["minutes"])
_LON = int(_os.environ.get("SCREEN_LON_LIMIT_H", "16"))
_MP, _MX = (float(_os.environ.get(k, d)) for k, d in (("SCREEN_MEL_PASS_H", "21"), ("SCREEN_MEL_MAX_H", "23")))  # pass up to _MP, borderline up to _MX
LIM = {"LON": ((_LON - 1) * 60, (_LON + 1) * 60), "MEL": (_MP * 60, _MX * 60)}
OSRM_SRC = "OSRM road routing on OpenStreetMap (router.project-osrm.org), free-flow driving time"
def transfer(c, airport):
    """returns (minutes, mode, source)"""
    tag = c[8]
    if c[0] == "khasab" and airport == "DXB":
        t = TR["musandam_khasab"]; return 180, "road DXB→Khasab incl. Tibat border", "; ".join(t["sources"][:3])
    if tag == "road":
        o = OSRM.get(f"{c[0]}|{airport}", {})
        return o.get("min"), f"road {o.get('km')} km", OSRM_SRC
    if tag == "praslin_flight":
        t = TR[tag]; return 20 + 24 + 90, "Air Seychelles SEZ→PRI 20 min + 24 min road + 90 min assumed connection", "; ".join(t["sources"][:3])
    if tag == "boracay_boat" and airport == "KLO":
        t = TR[tag]; return 175, "road Kalibo→Caticlan + boat", "; ".join(t["sources"][:3])
    t = TR[tag]
    m = t.get("total_with_min_connection_min") or t.get("total_transfer_min")
    return m, t["description"], "; ".join(t["sources"][:3])
def lay_min(s):
    h = re.search(r"(\d+)\s*hour", s or ""); m = re.search(r"(\d+)\s*minute", s or "")
    return (int(h.group(1)) * 60 if h else 0) + (int(m.group(1)) if m else 0)
def options(c, side):
    out = []
    for it in [x for x in P1.get(f"{c[0]}|{side}", []) if None not in x["via"]]:
        lays = [lay_min(x) for x in it["layovers"]]
        out.append(dict(kind="published", route="-".join([it["orig"]] + it["via"] + [it["dest"]]), airport=it["dest"], flight_min=it["minutes"] - sum(lays),
                        layovers=lays, minutes=it["minutes"], flights=it["flights"], airlines=it["airlines"], fetched=it["fetched"][:10],
                        src=f"FlightAware Flight Finder https://www.flightaware.com/live/findflight?origin={it['orig']}&destination={it['dest']} (accessed {it['fetched'][:10]}; schedules for the week of access)"))
    for it in P2.get(f"{c[0]}|{side}", []):
        a, b = it["legA"], it["legB"]
        la = [lay_min(x) for x in a["layovers"]]; lb = [lay_min(x) for x in b["layovers"]]
        lays = la + [it["wait"]] + lb
        out.append(dict(kind="constructed", route=it["route"], airport=it["dest"], flight_min=it["minutes"] - sum(lays), layovers=lays, minutes=it["minutes"],
                        flights=it["flights"], airlines=it["airlines"], fetched=it.get("fetched", "2026-12-21"),
                        src=f"FlightAware Flight Finder legs {a['orig']}→{it['hub']} and {it['hub']}→{it['dest']} (accessed {it.get('fetched', '2026-12-21')}); connection built by matching times, assuming daily operation and ≥90 min connection"))
    res = []
    for o in out:
        tm, mode, tsrc = transfer(c, o["airport"])
        if tm is None: continue
        o.update(transfer_min=tm, transfer_mode=mode, transfer_src=tsrc, total_min=o["minutes"] + tm)
        res.append(o)
    return sorted(res, key=lambda x: x["total_min"])
def status(total, side):
    if total is None: return "FAIL"
    lo, hi = LIM[side]
    return "PASS" if total <= lo else ("BORDERLINE" if total <= hi else "FAIL")
def best(c, side):
    o = options(c, side)
    if not o: return None, "FAIL"
    return o[0], status(o[0]["total_min"], side)
