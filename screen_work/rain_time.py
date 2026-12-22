"""Time raining, 08:00-20:00 local, for each place and period. Observed (airport reports) and modelled (NASA POWER). Writes rain_time.json"""
import csv, glob, json, os, re
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from collections import defaultdict
from metar_rain import AP, FIRST
CL = json.load(open("climate.json"))
W = {"P1": ("0321", "0404"), "P2": ("0417", "0430"), "P3": ("0518", "0531")}
RAIN = re.compile(r"(?<!VC)(?:^|[+-]|SH|TS|FZ|\b)(?:SH|TS|FZ)?(?:DZ|RA|SN|SG|PL|GR|GS|UP)")
def raining(code): return any(RAIN.search(t) and not t.startswith("VC") for t in code.split())
def stats(days):
    """days: list of 12-hour lists of rain share per hour -> hours per day, share of days with >=1 h, share with >=4 h (washouts)"""
    h = [sum(d) / len(d) * 12 for d in days]; n = len(h)
    return dict(n=n, hours=sum(h) / n, any=100 * sum(x >= .5 for x in h) / n, wash=100 * sum(x >= 4 for x in h) / n)
def metar(i):
    tz = ZoneInfo(CL[i]["P1"]["tz"]); B = defaultdict(lambda: defaultdict(list)); codes = 0
    for f in glob.glob(f"metar_cache/{AP[i]}_*.csv"):
        rows = [r for r in list(csv.reader(open(f)))[1:] if len(r) > 2]
        # skip years without weather codes: "no code" must mean dry, not missing
        if int(f[-8:-4]) < FIRST or sum(r[2] not in ("M", "") for r in rows) < max(5, .005 * len(rows)): continue
        for r in rows:
            t = datetime.strptime(r[1], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc).astimezone(tz)
            if 8 <= t.hour < 20: B[t.strftime("%Y%m%d")][t.hour].append(raining(r[2])); codes += r[2] not in ("M", "")
    out = {}
    for p, (a, b) in W.items():
        D = [[sum(v) / len(v) for v in hrs.values()] for d, hrs in B.items() if a <= d[4:] <= b and len(hrs) >= 8]
        if len(D) >= 60 and codes >= 100: out[p] = dict(stats(D), years=len({d[:4] for d, h in B.items() if a <= d[4:] <= b and len(h) >= 8}))
    return out
def power(i, mm):
    d = json.load(open(f"om_rain/power_{i}.json")); D = defaultdict(list)
    for k, v in d.items():
        if 8 <= int(k[8:]) < 20: D[k[:8]].append(float(v >= mm))
    return {p: stats([x for k, x in D.items() if a <= k[4:] <= b]) for p, (a, b) in W.items()}
if __name__ == "__main__":
    ids = [os.path.basename(f)[6:-5] for f in glob.glob("om_rain/power_*.json")]
    out = {i: dict(obs=metar(i) if i in AP else {}, **{f"nasa{m}": power(i, m) for m in (.1, .2, .3, .5)}) for i in ids}
    json.dump(out, open("rain_time.json", "w"), indent=0)
    import statistics as s
    prs = [(i, p) for i in out for p in out[i]["obs"]]
    print("pairs", len(prs), "years", min(out[i]["obs"][p]["years"] for i, p in prs), "-", max(out[i]["obs"][p]["years"] for i, p in prs))
    for m in (.1, .2, .3, .5):
        x = [out[i][f"nasa{m}"][p]["hours"] for i, p in prs]; y = [out[i]["obs"][p]["hours"] for i, p in prs]
        print(m, "NASA/observed mean", round(s.mean(x), 2), round(s.mean(y), 2), "corr", round(s.correlation(x, y), 2), "typical error h", round(s.median(abs(a - b) for a, b in zip(x, y)), 2))
