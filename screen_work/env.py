"""Air quality (Open-Meteo Air Quality API, CAMS global, us_aqi) and SST (Open-Meteo Marine API) for 2023-2026."""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from candidates import C
YRS = [2023, 2024, 2025, 2026]
PER = {"P1": ("03-21", "04-04"), "P2": ("04-17", "04-30"), "P3": ("05-18", "05-31")}
def get(url):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(url, timeout=90))
        except Exception as e:
            if i == 4: return {"error": str(e)}
            time.sleep(10 * (i + 1))
def aq(cid, lat, lon, y):
    f = f"aq_cache/{cid}_{y}.json"
    if not os.path.exists(f):
        json.dump(get(f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&hourly=us_aqi,pm2_5,dust&start_date={y}-03-21&end_date={y}-05-31&timezone=auto"), open(f, "w"))
OFFS = [(0, 0), (0.1, 0), (-0.1, 0), (0, 0.1), (0, -0.1), (0.2, 0), (-0.2, 0), (0, 0.2), (0, -0.2), (0.3, 0.3), (-0.3, -0.3), (0.3, -0.3), (-0.3, 0.3)]
def sst(cid, lat, lon, y):
    f = f"sst_cache/{cid}_{y}.json"
    if os.path.exists(f): return
    for dla, dlo in OFFS:
        d = get(f"https://marine-api.open-meteo.com/v1/marine?latitude={lat+dla}&longitude={lon+dlo}&hourly=sea_surface_temperature&start_date={y}-03-21&end_date={y}-05-31&timezone=auto")
        v = [x for x in d.get("hourly", {}).get("sea_surface_temperature", []) if x is not None]
        if len(v) > 100:
            d["offset"] = [dla, dlo]; json.dump(d, open(f, "w")); return
    json.dump({"error": "no sea grid cell within 0.3 deg"}, open(f, "w"))
def summ(cid, coastal):
    out = {}
    for p, (a, b) in PER.items():
        aqv, daymax, sv, used = [], {}, [], set()
        for y in YRS:
            lo, hi = f"{y}-{a}", f"{y}-{b}"
            d = json.load(open(f"aq_cache/{cid}_{y}.json"))
            for t, v in zip(d.get("hourly", {}).get("time", []), d.get("hourly", {}).get("us_aqi", [])):
                if v is not None and lo <= t[:10] <= hi:
                    aqv.append(v); daymax[t[:10]] = max(daymax.get(t[:10], 0), v)
            if coastal:
                s = json.load(open(f"sst_cache/{cid}_{y}.json"))
                if "offset" in s: used.add(tuple(s["offset"]))
                for t, v in zip(s.get("hourly", {}).get("time", []), s.get("hourly", {}).get("sea_surface_temperature", [])):
                    if v is not None and lo <= t[:10] <= hi: sv.append(v)
        out[p] = dict(aqi_mean=sum(aqv) / len(aqv) if aqv else None,
                      aqi_daymax_mean=sum(daymax.values()) / len(daymax) if daymax else None,
                      pct_days_max_over150=100 * sum(1 for v in daymax.values() if v > 150) / len(daymax) if daymax else None,
                      sst=sum(sv) / len(sv) if sv else None, sst_offsets=sorted(used))
    return out
if __name__ == "__main__":
    ids = sys.argv[1:]
    cs = [c for c in C if c[0] in ids]
    jobs = [(aq, c[0], c[4], c[5], y) for c in cs for y in YRS] + [(sst, c[0], c[4], c[5], y) for c in cs if c[6] for y in YRS]
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda j: j[0](*j[1:]), jobs))
    res = json.load(open("env.json")) if os.path.exists("env.json") else {}
    for c in cs:
        res[c[0]] = summ(c[0], c[6]); print(c[0], {p: (round(v["aqi_mean"] or -1), v["sst"] and round(v["sst"], 1)) for p, v in res[c[0]].items()})
    json.dump(res, open("env.json", "w"), indent=1)
