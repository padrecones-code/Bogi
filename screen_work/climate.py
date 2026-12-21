"""Open-Meteo ERA5 climate for each period, 2006-2025 (20 complete years)."""
import json, math, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from candidates import C
YEARS = range(2006, 2026)
PER = {"P1": ("03-21", "04-04"), "P2": ("04-17", "04-30"), "P3": ("05-18", "05-31")}
DAILY = "temperature_2m_max,temperature_2m_min,precipitation_sum,sunshine_duration,wind_speed_10m_mean"
HOURLY = "temperature_2m,dew_point_2m"

def get(url, tries=6):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(url, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(30 * (i + 1)); continue
            if i == tries - 1: raise
            time.sleep(5)
        except Exception:
            if i == tries - 1: raise
            time.sleep(5)

def fetch(cid, lat, lon, y):
    f = f"om_year/{cid}_{y}.json"
    if os.path.exists(f): return
    url = (f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}"
           f"&start_date={y}-03-21&end_date={y}-05-31&daily={DAILY}&hourly={HOURLY}&timezone=auto&models=era5")
    d = get(url)
    json.dump(d, open(f, "w"))

def rh_from(t, td):  # Magnus (Alduchov & Eskridge 1996)
    a, b = 17.625, 243.04
    return 100 * math.exp(a * td / (b + td)) / math.exp(a * t / (b + t))

def heat_index_c(tc, rh):
    """US NWS heat index (Rothfusz regression with NWS adjustments)."""
    T = tc * 9 / 5 + 32
    hi = 0.5 * (T + 61.0 + (T - 68.0) * 1.2 + rh * 0.094)
    if (hi + T) / 2 >= 80:
        hi = (-42.379 + 2.04901523 * T + 10.14333127 * rh - 0.22475541 * T * rh - 0.00683783 * T * T
              - 0.05481717 * rh * rh + 0.00122874 * T * T * rh + 0.00085282 * T * rh * rh - 0.00000199 * T * T * rh * rh)
        if rh < 13 and 80 <= T <= 112:
            hi -= ((13 - rh) / 4) * math.sqrt((17 - abs(T - 95)) / 17)
        elif rh > 85 and 80 <= T <= 87:
            hi += ((rh - 85) / 10) * ((87 - T) / 5)
    return (hi - 32) * 5 / 9

def summarise(cid, per):
    days = []
    meta = None
    for y in YEARS:
        d = json.load(open(f"om_year/{cid}_{y}.json"))
        lo, hi = f"{y}-{PER[per][0]}", f"{y}-{PER[per][1]}"
        meta = meta or dict(grid_lat=d["latitude"], grid_lon=d["longitude"], elev=d.get("elevation"), tz=d.get("timezone"))
        H = d["hourly"]; D = d["daily"]
        HIDX = {}
        for j, t in enumerate(H["time"]): HIDX.setdefault(t[:10], []).append(j)
        for i, day in enumerate(D["time"]):
            if not (lo <= day <= hi): continue
            hrs = HIDX.get(day, [])
            temps = [(H["temperature_2m"][j], j) for j in hrs if H["temperature_2m"][j] is not None]
            if len(temps) < 20: continue
            tmax, jmax = max(temps)
            td = H["dew_point_2m"][jmax]
            tds = [H["dew_point_2m"][j] for j in hrs if H["dew_point_2m"][j] is not None]
            rh = rh_from(tmax, td)
            days.append(dict(tmax=tmax, tmax_daily=D["temperature_2m_max"][i], tmin=D["temperature_2m_min"][i],
                             td_at_max=td, td_mean=sum(tds) / len(tds), hi=heat_index_c(tmax, rh),
                             pr=D["precipitation_sum"][i], sun=(D["sunshine_duration"][i] or 0) / 3600,
                             wind=D["wind_speed_10m_mean"][i]))
    n = len(days)
    avg = lambda k: sum(x[k] for x in days if x[k] is not None) / max(1, sum(1 for x in days if x[k] is not None))
    return dict(n_days=n, tmax=avg("tmax_daily"), tmin=avg("tmin"), td_at_max=avg("td_at_max"), td_mean=avg("td_mean"),
                hi=avg("hi"), sun=avg("sun"), wind=avg("wind"),
                wet_pct=100 * sum(1 for x in days if (x["pr"] or 0) >= 1.0) / n, precip_mm_day=avg("pr"), **meta)

if __name__ == "__main__":
    ids = sys.argv[1:]
    todo = [(c[0], c[4], c[5], y) for c in C if c[0] in ids for y in YEARS]
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(lambda a: fetch(*a), todo))
    res = json.load(open("climate.json")) if os.path.exists("climate.json") else {}
    for cid in ids:
        if not all(os.path.exists(f"om_year/{cid}_{y}.json") for y in YEARS): print(cid, "incomplete"); continue
        res[cid] = {p: summarise(cid, p) for p in PER}
        print(cid, {p: {k: round(v, 1) if isinstance(v, float) else v for k, v in res[cid][p].items() if k in ("tmax","td_at_max","hi","sun","wet_pct","wind")} for p in PER})
    json.dump(res, open("climate.json", "w"), indent=1)
