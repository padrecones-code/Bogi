"""What changes if the wet-days limit is replaced by average daytime hours of rain. Usage: python3 rain_rescore.py [pass_h] [borderline_h]"""
import json, sys
PASS_H, MAX_H = (float(x) for x in (sys.argv[1:3] or (1.0, 1.5)))
src = open("round2.py").read().split("out = []")[0].replace("open(f\"rows{SFX or '_r2'}.json\")", "open('rows_26h.json')")
exec(src)
T = json.load(open("rain_time.json")); O = {(o["id"], o["period"]): o for o in json.load(open("round2_26h.json"))}
def verdict(t, dew, hi, sun, hours):
    # reuse the scoring rule: 0 = inside the rain limit, 28 = within its tolerance, 99 = over
    return score(t, dew, hi, sun, 0 if hours <= PASS_H else 28 if hours <= MAX_H else 99)[0]
res = []
for r in R:
    i, p = r["id"], r["period"][:2]; o = O[i, r["period"]]
    if i not in T or r["region"] == "Americas" or r["step1_travel"] == "FAIL" or r["step2_advice"] != "PASS": continue
    ob = T[i]["obs"].get(p); h = (ob or T[i]["nasa0.5"][p])["hours"]; w = (ob or T[i]["nasa0.5"][p])["wash"]
    if num(r.get("us_aqi_mean")) and r["us_aqi_mean"] > 150: v = "FAIL"
    elif i == "jebelakhdar":
        ts = r["station_tmax_c"]; v = score(ts, r["dewpoint_at_tmax_c"], heat_index_c(ts, min(100, rh_from(ts, r["dewpoint_at_tmax_c"]))), r["sunshine_h"], 0)[0]
    else: v = verdict(r["tmax_c"], r["dewpoint_at_tmax_c"], r["heat_index_c"], r["sunshine_h"], h)
    if v == "PASS" and r["step1_travel"] == "BORDERLINE": v = "BORDERLINE"
    ts = r.get("station_tmax_c"); d = r["dewpoint_at_tmax_c"]
    # the same test on weather-station temperature and sunshine
    sc = verdict(ts, d, heat_index_c(ts, min(100, rh_from(ts, d))), r["station_sunshine_h"] if num(r.get("station_sunshine_h")) else r["sunshine_h"], h) if num(ts) else "no station"
    res.append(dict(id=i, station=sc, dew=d, air=r.get("pct_days_aqi_max_over_150"), season=r.get("monsoon_wet_season"), p=p, name=r["destination"], old=o["verdict"], new=v, hours=h, wash=w, src="obs" if ob else "nasa", years=ob["years"] if ob else 20, era5=r["wet_days_pct"], stn=r.get("station_wet_days_pct"), t=(r["tmax_c"], r.get("station_tmax_c")), sun=(r["sunshine_h"], r.get("station_sunshine_h")), nasa=T[i]["nasa0.5"][p]["hours"]))
if __name__ == "__main__":
    rk = dict(PASS=0, BORDERLINE=1, FAIL=2)
    for title, f in (("ADDED", lambda x: x["old"] == "FAIL" and x["new"] != "FAIL"), ("UPGRADED", lambda x: x["old"] == "BORDERLINE" and x["new"] == "PASS"), ("WORSE", lambda x: rk[x["new"]] > rk[x["old"]])):
        L = [x for x in res if f(x)]; print(f"\n{title} {len(L)}")
        for x in sorted(L, key=lambda x: (x["p"], x["hours"])): print(x["p"], x["new"][:6], "stn", x["station"][:6], x["name"][:32], f"| {x['hours']:.2f} h {x['src']}{x['years']} (nasa {x['nasa']:.2f}) wash {x['wash']:.0f}% | wet {x['era5']}/{x['stn']} | hi {x['t']} sun {x['sun']}")
    print({p: {v: sum(x["p"] == p and x["new"] == v for x in res) for v in ("PASS", "BORDERLINE")} for p in ("P1", "P2", "P3")})
