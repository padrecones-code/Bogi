import json, csv, os, re
from candidates import C
SUFFIX = os.environ.get("SCREEN_SUFFIX", "")
import travel_final as T, advice
from crit import judge
from wiki_map import W

import re as _re, html as _html
def clean_wiki(t, page):
    t = t or ""
    t = _re.sub(r"<ref[^>]*/>", "", t)
    t = _re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=_re.S)
    t = _re.sub(r"\{\{convert\|([^|}]*)\|([^|}]*)[^{}]*\}\}", r"\1 \2", t)
    while _re.search(r"\{\{[^{}]*\}\}", t):
        t = _re.sub(r"\{\{[^{}]*\}\}", "", t)
    t = _re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t)
    t = _re.sub(r"[A-Z][^|(),]*(?:\([^()|]*\))?\|", "", t)
    t = _html.unescape(_re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
    t = _re.sub(r"\s+", " ", t).strip(" ,")
    t = t.replace(",)", ")").replace("( ", "(")
    return t or f"Wikipedia article '{page}' (table names no station)"

CL = json.load(open("climate.json")); ENV = json.load(open("env.json")); CY = json.load(open("cyclones.json")); HZ = json.load(open("hazards.json"))
WIKI = json.load(open("wiki_station.json")) if os.path.exists("wiki_station.json") else {}
PERS = ["P1", "P2", "P3"]; PLAB = {"P1": "Easter 21 Mar–4 Apr", "P2": "Late April 17–30 Apr", "P3": "Late May 18–31 May"}
CHECKED = "2026-12-21"
def r1(x): return None if x is None else round(x, 1)
import datetime as _dt
_MON = ["Feb", "Mar", "Apr", "May", "Jun"]
_ML = {"Feb": 28, "Mar": 31, "Apr": 30, "May": 31, "Jun": 30}
_MNUM = {"Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6}
_PDAYS = {"P1": ("2027-03-21", "2027-04-04"), "P2": ("2027-04-17", "2027-04-30"), "P3": ("2027-05-18", "2027-05-31")}
def _centre(m):  # mid-point of the month, in days since 1 Jan 2027
    return (_dt.date(2027, _MNUM[m], 1) - _dt.date(2027, 1, 1)).days + _ML[m] / 2
def _interp(vals, t):
    """vals: month -> value (may be None). Linear interpolation between mid-month points at time t."""
    for a, b in zip(_MON, _MON[1:]):
        ca, cb = _centre(a), _centre(b)
        if ca <= t <= cb:
            if vals.get(a) is None or vals.get(b) is None: return None
            return vals[a] + (vals[b] - vals[a]) * (t - ca) / (cb - ca)
    return None
def station(cid, p):
    """Station normals for the period's own days: each monthly normal sits at mid-month, daily values are
    interpolated linearly between neighbouring months, then averaged over the period's calendar days."""
    s = WIKI.get(cid)
    if not s or not s.get("box"): return None
    b = s["box"]
    d0, d1 = (_dt.date.fromisoformat(x) for x in _PDAYS[p])
    ts = [(d0 - _dt.date(2027, 1, 1)).days + i + 0.5 for i in range((d1 - d0).days + 1)]
    def per(fn):
        vals = {m: (fn(m) if b.get(m) else None) for m in _MON}
        xs = [_interp(vals, t) for t in ts]
        return None if any(x is None for x in xs) else sum(xs) / len(xs)
    hi = per(lambda m: b[m]["high"])
    lo = per(lambda m: b[m]["low"])
    sun = per(lambda m: (b[m]["d_sun"] if b[m]["d_sun"] is not None else (b[m]["sun"] / _ML[m] if b[m]["sun"] is not None else None)))
    wet = per(lambda m: (100 * b[m]["precip_days"] / _ML[m] if b[m]["precip_days"] is not None else None))
    return dict(name=b["location"], page=s["title"], tmax=hi, tmin=lo, sun=sun, wet=wet, unit=b.get("raindays_unit") or "unspecified")
rows = []; summary = {}
for c in C:
    cid = c[0]
    tr = {}
    for side in ("LON", "MEL"):
        b, st = T.best(c, side); tr[side] = (b, st)
    s1 = "FAIL" if "FAIL" in (tr["LON"][1], tr["MEL"][1]) else ("BORDERLINE" if "BORDERLINE" in (tr["LON"][1], tr["MEL"][1]) else "PASS")
    s1_reason = "; ".join(f"{'London' if s == 'LON' else 'Melbourne'} {(tr[s][0]['total_min'] / 60):.1f} h" if tr[s][0] else f"{'London' if s == 'LON' else 'Melbourne'}: no itinerary found in FlightAware schedules" for s in ("LON", "MEL") if tr[s][1] != "PASS")
    f_lv, f_note, f_upd, f_url = advice.fcdo(c)
    sr_lv, sr_note, sr_upd, sr_src, sr_conf = advice.smartraveller(c)
    if s1 != "FAIL":
        bad = []
        if f_lv != "none": bad.append(f"FCDO advises against {'all but essential' if f_lv == 'AABE' else 'all'} travel")
        if sr_lv in (3, 4): bad.append(f"Smartraveller Level {sr_lv}")
        s2 = "FAIL" if bad else "PASS"; s2_reason = "; ".join(bad)
        if s2 == "PASS" and sr_lv is None and c[2] != "Australia": s2_reason = "Smartraveller: no data (no advice page found)"
    else:
        s2, s2_reason = "not assessed (failed Step 1)", ""
    for p in PERS:
        row = dict(id=cid, destination=c[1], country=c[2], region=c[3], period=p, period_dates=PLAB[p], lat=c[4], lon=c[5], coastal="yes" if c[6] else "no")
        for side, lab in (("LON", "london"), ("MEL", "melbourne")):
            b, st = tr[side]
            if b:
                row.update({f"{lab}_routing": b["route"] + f" + {b['transfer_mode']}", f"{lab}_airlines": "; ".join(b["airlines"]), f"{lab}_flights": " ".join(b["flights"]),
                            f"{lab}_itinerary_type": b["kind"], f"{lab}_flight_time_h": r1(b["flight_min"] / 60), f"{lab}_layovers_h": "+".join(f"{x / 60:.1f}" for x in b["layovers"]) or "0",
                            f"{lab}_transfer_h": r1(b["transfer_min"] / 60), f"{lab}_total_h": r1(b["total_min"] / 60), f"{lab}_status": st,
                            f"{lab}_source": b["src"] + " | transfer: " + b["transfer_src"]})
            else:
                row.update({f"{lab}_routing": "no data: no itinerary found", f"{lab}_status": "FAIL (no data)", f"{lab}_source": "FlightAware Flight Finder, direct/1-stop and hub-chained searches, accessed 2026-12-21"})
        row.update(step1_travel=s1, step1_reason=s1_reason)
        row.update(fcdo_advice={"none": "no advice against travel", "AABE": "advise against all but essential travel", "AAT": "advise against all travel"}[f_lv],
                   fcdo_detail=f_note, fcdo_page_updated=f_upd, fcdo_checked=CHECKED, fcdo_url=f_url,
                   smartraveller_level=sr_lv if sr_lv is not None else ("n/a (Australia is domestic for the Melbourne traveller)" if c[2] == "Australia" else "no data"), smartraveller_detail=sr_note[:300], smartraveller_updated=sr_upd,
                   smartraveller_checked=CHECKED + " (via search-engine summaries; site blocked from this environment)", smartraveller_confidence=sr_conf, smartraveller_source=sr_src,
                   step2_advice=s2, step2_reason=s2_reason)
        s3 = "not assessed"
        if s2 == "PASS" and cid in CL:
            v = CL[cid][p]; st3, nb, s3 = judge(v)
            row.update(era5_grid=f"{v['grid_lat']},{v['grid_lon']}", tmax_c=r1(v["tmax"]), tmax_status=st3["tmax"], dewpoint_at_tmax_c=r1(v["td_at_max"]), dewpoint_status=st3["dew"],
                       dewpoint_daily_mean_c=r1(v["td_mean"]), heat_index_c=r1(v["hi"]), heat_index_status=st3["hi"], sunshine_h=r1(v["sun"]), sunshine_status=st3["sun"],
                       wet_days_pct=r1(v["wet_pct"]), wet_days_status=st3["wet"], n_borderline=nb, tmin_c=r1(v["tmin"]), tmin_flag="below 15°C" if v["tmin"] < 15 else "",
                       wind_kmh=r1(v["wind"]) if c[6] else "n/a (inland)", wind_flag="≥20 km/h" if c[6] and v["wind"] >= 20 else "")
            e = ENV.get(cid, {}).get(p, {})
            row.update(sea_temp_c=(r1(e.get("sst")) if e.get("sst") is not None else "no data (no sea cell within 0.3°)") if c[6] else "n/a (inland)", sea_temp_flag=("below 24°C" if c[6] and e.get("sst") is not None and e["sst"] < 24 else ("no data" if c[6] and e.get("sst") is None else "")),
                       us_aqi_mean=r1(e.get("aqi_mean")), us_aqi_daily_max_mean=r1(e.get("aqi_daymax_mean")), pct_days_aqi_max_over_150=r1(e.get("pct_days_max_over150")))
            if e.get("aqi_mean") is not None and e["aqi_mean"] > 150: s3 = "FAIL"; row["aqi_fail"] = "typical US AQI > 150"
            stn = station(cid, p)
            if stn:
                dis = []
                if stn["tmax"] is not None and abs(stn["tmax"] - v["tmax"]) >= 1.5: dis.append(f"high {stn['tmax']:.1f} vs ERA5 {v['tmax']:.1f}")
                if stn["sun"] is not None and abs(stn["sun"] - v["sun"]) >= 1.5: dis.append(f"sun {stn['sun']:.1f} h vs ERA5 {v['sun']:.1f} h")
                if stn["wet"] is not None and abs(stn["wet"] - v["wet_pct"]) >= 10: dis.append(f"wet days {stn['wet']:.0f}% vs ERA5 {v['wet_pct']:.0f}%")
                row.update(station_name=clean_wiki(stn["name"], stn["page"]), station_page=f"https://en.wikipedia.org/wiki/{stn['page'].replace(' ', '_')}", station_tmax_c=r1(stn["tmax"]), station_tmin_c=r1(stn["tmin"]),
                           station_sunshine_h=r1(stn["sun"]) if stn["sun"] is not None else "no data", station_wet_days_pct=r1(stn["wet"]) if stn["wet"] is not None else "no data",
                           station_raindays_threshold=_html.unescape(_re.sub(r"<!--.*?-->", "", stn["unit"] or "", flags=_re.S).strip() or "unspecified").replace("\xa0", " "), station_material_disagreement="; ".join(dis))
            else:
                row.update(station_name="no data", station_material_disagreement=WIKI.get(cid, {}).get("note", "no station table found"))
        elif s2 == "PASS":
            s3 = "no data"
        row["step3_climate"] = s3
        y = CY[cid][p]; h = HZ.get(cid, {})
        row.update(cyclones_within_300km_1981_2025=y["n_storms"], cyclone_years_of_45=y["n_years"], cyclone_storms="; ".join(y["storms"]),
                   monsoon_wet_season=(h.get("monsoon", {}).get(p) or ""), monsoon_source=h.get("monsoon", {}).get("source", ""),
                   smoke_haze_dust=(h.get("haze_dust", {}).get(p) or ""), haze_source=h.get("haze_dust", {}).get("source", ""),
                   malaria=("yes" if h.get("malaria", {}).get("flag") else ("no" if h.get("malaria", {}).get("flag") is False else "no data")) + (": " + h["malaria"]["text"] if h.get("malaria", {}).get("text") else ""),
                   malaria_source=h.get("malaria", {}).get("source", ""))
        steps = [("Step 1 travel", s1, row["step1_reason"]), ("Step 2 advice", s2, row["step2_reason"]), ("Step 3 climate", s3, "")]
        overall, failed, why = "PASS", "", ""
        for name, st, reason in steps:
            if st.startswith("not assessed"): break
            if st in ("FAIL", "no data"):
                overall, failed = "FAIL", name
                if name == "Step 3 climate" and s3 == "FAIL":
                    why = "; ".join(f"{k} {row.get(k2)} ({row.get(k + '_status')})" for k, k2 in (("tmax", "tmax_c"), ("dewpoint", "dewpoint_at_tmax_c"), ("heat_index", "heat_index_c"), ("sunshine", "sunshine_h"), ("wet_days", "wet_days_pct")) if row.get(k + "_status") != "PASS")
                    if row.get("aqi_fail"): why += "; " + row["aqi_fail"]
                else: why = reason
                break
            if st == "BORDERLINE": overall = "BORDERLINE"
        row.update(overall=overall, failed_at=failed, fail_reason=why)
        if "tmax_c" in row:
            row.update(
                climate_source="Open-Meteo Historical Weather API (ERA5), archive-api.open-meteo.com, 2006-2025, accessed 2026-12-21",
                sea_temp_source="Open-Meteo Marine API sea_surface_temperature, 2023-2026, accessed 2026-12-21" if c[6] else "",
                aqi_source="Open-Meteo Air Quality API (CAMS global) us_aqi, 2023-2026, accessed 2026-12-21",
                cyclone_source="IBTrACS v04r01 (NOAA NCEI), storms >=34 kt within 300 km, 1981-2025, accessed 2026-12-21")
        rows.append(row)
cols = []
for r in rows:
    for k in r:
        if k not in cols: cols.append(k)
with open(f"../screen_results{SUFFIX}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
json.dump(rows, open(f"rows{SUFFIX}.json", "w"), indent=0)
import collections
print(len(rows), collections.Counter((r["period"], r["overall"]) for r in rows))
