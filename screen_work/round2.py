"""Round 2 scoring (22 Dec 2026): Americas excluded; hotter places allowed when the air is dry.
Reads rows_r2.json (assemble.py run with SCREEN_EXTRA=1 SCREEN_SUFFIX=_r2)."""
import json, os
from climate import rh_from, heat_index_c
SFX = os.environ.get("ROUND_SUFFIX", "")  # "" = round two; "_26h" = the 25-26 h Melbourne limit
R = json.load(open(f"rows{SFX or '_r2'}.json"))
num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
def band(x, lo, hi, tol):
    return "PASS" if lo <= x <= hi else ("BORDERLINE" if lo - tol <= x <= hi + tol else "FAIL")
def score(t, dew, hi, sun, wet):
    """Returns (verdict, route, statuses). Route 'original' = the first-round rules; 'hot-dry' = high 32-36 C with dew point <= 18 C."""
    base = dict(sunshine=band(sun, 7, 99, 1), wet_days=band(wet, 0, 25, 5))
    a = dict(base, high=band(t, 26, 32, 1), dew_point=band(dew, -99, 20, 1), heat_index=band(hi, -99, 34, 1))
    # heat index is reported but not enforced on the hot-dry route: 35-36 C at a 14-18 C dew point always exceeds 34
    b = dict(base, high="PASS" if 32 < t <= 36 else "FAIL", dew_point="PASS" if dew <= 18 else "FAIL")
    def v(s):
        n = sum(x == "BORDERLINE" for x in s.values())
        return "FAIL" if "FAIL" in s.values() or n > 1 else ("BORDERLINE" if n else "PASS")
    rank = {"PASS": 0, "BORDERLINE": 1, "FAIL": 2}
    va, vb = v(a), v(b)
    return (va, "original", a) if rank[va] <= rank[vb] else (vb, "hot-dry", b)
out = []
for r in R:
    o = dict(id=r["id"], destination=r["destination"], country=r["country"], period=r["period"], region=r["region"])
    amer = r["region"] == "Americas"
    s1, s2 = r["step1_travel"], r["step2_advice"]
    o.update(london_h=r.get("london_total_h"), melbourne_h=r.get("melbourne_total_h"), travel=s1, advice=s2)
    if amer: o.update(verdict="EXCLUDED", why="North/South America or Hawaii, excluded by request"); out.append(o); continue
    if s1 == "FAIL": o.update(verdict="FAIL", why="travel: " + str(r.get("step1_reason"))); out.append(o); continue
    if s2 != "PASS": o.update(verdict="FAIL", why="advice: " + str(r.get("step2_reason"))); out.append(o); continue
    if not num(r.get("tmax_c")): o.update(verdict="FAIL", why="no climate data"); out.append(o); continue
    t, dew, hi, sun, wet = r["tmax_c"], r["dewpoint_at_tmax_c"], r["heat_index_c"], r["sunshine_h"], r["wet_days_pct"]
    vd, route, st = score(t, dew, hi, sun, wet)
    aqi = r.get("us_aqi_mean")
    if num(aqi) and aqi > 150: vd = "FAIL"; st["air_quality"] = "FAIL"
    sv = None
    if num(r.get("station_tmax_c")):
        ts = r["station_tmax_c"]
        ss = r["station_sunshine_h"] if num(r.get("station_sunshine_h")) else sun
        sw = r["station_wet_days_pct"] if num(r.get("station_wet_days_pct")) else wet
        sv = score(ts, dew, heat_index_c(ts, min(100, rh_from(ts, dew))), ss, sw)[0]
        if num(aqi) and aqi > 150: sv = "FAIL"
    if r["id"] == "jebelakhdar":
        # the ERA5 square averages in ground far below the ~2,000 m plateau, so the station at Saiq decides
        vd = sv; ts = r["station_tmax_c"]; st = dict(st, high=band(ts, 26, 32, 1)); route = "original"
    if vd == "PASS" and s1 == "BORDERLINE": vd = "BORDERLINE"
    o.update(verdict=vd, route=route, why="; ".join(f"{k} {v}" for k, v in st.items() if v != "PASS"), high=t, low=r["tmin_c"], dew=dew, heat_index=hi, sun=sun, wet=wet,
             station=r.get("station_name"), st_high=r.get("station_tmax_c"), st_low=r.get("station_tmin_c"), st_sun=r.get("station_sunshine_h"), st_wet=r.get("station_wet_days_pct"),
             station_verdict=sv, sea=r.get("sea_temp_c"), aqi=aqi, aqi_days=r.get("pct_days_aqi_max_over_150"), malaria=r.get("malaria"), haze=r.get("smoke_haze_dust"), season=r.get("monsoon_wet_season"),
             london_type=r.get("london_itinerary_type"), melbourne_type=r.get("melbourne_itinerary_type"), london_routing=r.get("london_routing"), melbourne_routing=r.get("melbourne_routing"),
             london_status=r.get("london_status"), melbourne_status=r.get("melbourne_status"), climate_verdict=score(t, dew, hi, sun, wet)[0])
    out.append(o)
json.dump(out, open(f"round2{SFX}.json", "w"), indent=0, ensure_ascii=False)
if __name__ == "__main__":
    for p in ("P1", "P2", "P3"):
        print("=====", p)
        for o in out:
            if o["period"] == p and o["verdict"] in ("PASS", "BORDERLINE"):
                print(f"{o['verdict'][:4]} {o['route'][:3]} | {o['destination'][:34]} | hi {o['high']}/{o['st_high']} dew {o['dew']} HI {o['heat_index']} sun {o['sun']}/{o['st_sun']} wet {o['wet']}/{o['st_wet']} low {o['low']} aqi {o['aqi']} | L {o['london_h']} M {o['melbourne_h']} | stn {o['station_verdict']} | {o['why']}")
