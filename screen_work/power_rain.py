"""Hourly rain from NASA POWER (MERRA-2 model), local solar time, for the three periods, 2006-2025. Cached in om_rain/power_<id>.json"""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from rain_hours import ALL
KEEP = (("0321", "0404"), ("0417", "0430"), ("0518", "0531"))
def get(lat, lon, a, b):
    u = (f"https://power.larc.nasa.gov/api/temporal/hourly/point?parameters=PRECTOTCORR&community=AG&longitude={lon}&latitude={lat}&start={a}&end={b}&format=JSON&time-standard=LST")
    for k in range(4):
        try: return json.load(urllib.request.urlopen(u, timeout=110))["properties"]["parameter"]["PRECTOTCORR"]
        except Exception as e: err = e; time.sleep(5 * (k + 1))
    raise err
def fetch(i):
    f = f"om_rain/power_{i}.json"
    if os.path.exists(f): return
    try:
        c = ALL[i]; out = {}
        for a in (2006, 2016):
            d = get(c[4], c[5], f"{a}0101", f"{a + 9}1231")
            out.update({k: v for k, v in d.items() if v is not None and v >= 0 and any(x <= k[4:8] <= y for x, y in KEEP)})
        json.dump(out, open(f + ".tmp", "w")); os.replace(f + ".tmp", f)
    except Exception as e: print("failed", i, repr(e)[:120], flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex: list(ex.map(fetch, sys.argv[1:]))
    print("done")
