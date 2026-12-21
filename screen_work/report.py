import json, collections
from candidates import C
import os
SUFFIX = os.environ.get("SCREEN_SUFFIX", "")
rows = json.load(open(f"rows{SUFFIX}.json"))
by = collections.defaultdict(dict)
for r in rows: by[r["id"]][r["period"]] = r
ORDER = [c[0] for c in C]
PL = {"P1": "P1 Easter (21 Mar – 4 Apr 2027)", "P2": "P2 Late April (17 – 30 Apr 2027)", "P3": "P3 Late May (18 – 31 May 2027)"}
def nm(r):
    return r["destination"] if r["country"] in r["destination"] else r["destination"] + " (" + r["country"] + ")"
def f(x, d=1):
    return "–" if x in (None, "") else (f"{x:.{d}f}" if isinstance(x, (int, float)) else str(x))
def mark(r, k, sk):
    v = f(r.get(k)); s = r.get(sk)
    return v + (" (B)" if s == "BORDERLINE" else "")
def flags(r):
    out = []
    for lab, sk in (("high", "tmax_status"), ("dew point", "dewpoint_status"), ("heat index", "heat_index_status"), ("sunshine", "sunshine_status"), ("wet days", "wet_days_status")):
        if r.get(sk) == "BORDERLINE": out.append(f"climate borderline: {lab}")
    for side, lab in (("london", "London"), ("melbourne", "Melbourne")):
        if r.get(f"{side}_status") == "BORDERLINE": out.append(f"{lab} travel borderline")
        if r.get(f"{side}_itinerary_type") == "constructed": out.append(f"{lab} routing is a constructed connection")
    if r.get("station_material_disagreement"): out.append("station vs ERA5: " + r["station_material_disagreement"])
    if r.get("tmin_flag"): out.append(f"low {f(r.get('tmin_c'))}°C overnight")
    if r.get("wind_flag"): out.append("wind ≥20 km/h")
    if r.get("sea_temp_flag"): out.append("sea " + r["sea_temp_flag"])
    if r.get("cyclones_within_300km_1981_2025"): out.append(f"cyclones: {r['cyclones_within_300km_1981_2025']} storm(s) within 300 km in these weeks 1981–2025 ({r['cyclone_storms']})")
    if r.get("monsoon_wet_season"): out.append("season: " + r["monsoon_wet_season"].rstrip("."))
    if r.get("smoke_haze_dust"): out.append("haze/dust: " + r["smoke_haze_dust"].rstrip("."))
    if r.get("pct_days_aqi_max_over_150"): out.append(f"AQI: mean {f(r.get('us_aqi_mean'), 0)}, {f(r.get('pct_days_aqi_max_over_150'), 0)}% of days peak >150")
    if (r.get("malaria") or "").startswith("yes"): out.append("malaria: " + r["malaria"][5:].split(".")[0])
    if str(r.get("smartraveller_level")) == "no data": out.append("Smartraveller: no data")
    return "; ".join(out)
L = []
A = L.append
A(open(os.environ.get("SCREEN_INTRO", "report_intro.md")).read())
for p in ("P1", "P2", "P3"):
    A(f"\n## {PL[p]}: destinations that pass or are borderline\n")
    A("Listed by region, not ranked. (B) = borderline on that value. Travel times are door to door: flights + layovers + transfer to the destination.\n")
    A("| Destination | Result | High °C | Dew pt °C | Heat index °C | Sun h/day | Wet days % | Sea °C | Wind km/h | London h | Melbourne h | Flags |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    n = 0
    for cid in ORDER:
        r = by[cid][p]
        if r["overall"] not in ("PASS", "BORDERLINE"): continue
        n += 1
        A(f"| {nm(r)} | {r['overall']} | {mark(r,'tmax_c','tmax_status')} | {mark(r,'dewpoint_at_tmax_c','dewpoint_status')} | {mark(r,'heat_index_c','heat_index_status')} | {mark(r,'sunshine_h','sunshine_status')} | {mark(r,'wet_days_pct','wet_days_status')} | {f(r.get('sea_temp_c'))} | {f(r.get('wind_kmh'))} | {f(r.get('london_total_h'))}{' (B)' if r.get('london_status')=='BORDERLINE' else ''} | {f(r.get('melbourne_total_h'))}{' (B)' if r.get('melbourne_status')=='BORDERLINE' else ''} | {flags(r)} |")
    A(f"\n{n} destinations pass or are borderline in {p}.\n")
A("\n## Candidates that failed\n")
A("Every candidate that fails in at least one period. For Steps 1 and 2 the failure applies to all three periods. For Step 3 the failing values are given per period; F = fail, B = borderline (two or more borderlines = fail).\n")
A("| Candidate | Failed at | Why | Passes/borderline in |")
A("|---|---|---|---|")
for cid in ORDER:
    rs = by[cid]; r1 = rs["P1"]
    ok = [p for p in ("P1", "P2", "P3") if rs[p]["overall"] in ("PASS", "BORDERLINE")]
    if len(ok) == 3: continue
    if r1["failed_at"] in ("Step 1 travel", "Step 2 advice"):
        A(f"| {nm(r1)} | {r1['failed_at']} | {r1['fail_reason']} | – |")
    else:
        why = []
        for p in ("P1", "P2", "P3"):
            r = rs[p]
            if r["overall"] == "FAIL":
                parts = []
                for lab, k, sk in (("high", "tmax_c", "tmax_status"), ("dew", "dewpoint_at_tmax_c", "dewpoint_status"), ("HI", "heat_index_c", "heat_index_status"), ("sun", "sunshine_h", "sunshine_status"), ("wet", "wet_days_pct", "wet_days_status")):
                    if r.get(sk) in ("FAIL", "BORDERLINE"): parts.append(f"{lab} {f(r.get(k))} {r[sk][0]}")
                if r.get("aqi_fail"): parts.append(r["aqi_fail"])
                why.append(f"{p}: " + (", ".join(parts) or r.get("fail_reason") or r.get("step3_climate")))
        A(f"| {nm(r1)} | Step 3 climate | {'; '.join(why)} | {', '.join(ok) or '–'} |")
A("\n## Destinations that pass (or are borderline) in more than one period\n")
A("| Destination | P1 | P2 | P3 |")
A("|---|---|---|---|")
for cid in ORDER:
    rs = by[cid]; ok = [p for p in ("P1", "P2", "P3") if rs[p]["overall"] in ("PASS", "BORDERLINE")]
    if len(ok) >= 2:
        A(f"| {nm(rs['P1'])} | {rs['P1']['overall']} | {rs['P2']['overall']} | {rs['P3']['overall']} |")
A("\n## Borderline travel times to check in Google Flights\n")
A("Candidates still in contention (they pass or are borderline at Steps 2 and 3 in at least one period) are listed first. The rest fail another step anyway and are listed for completeness.\n")
A("| Destination | Origin | Total h | Routing | Itinerary | Still in contention? |")
A("|---|---|---|---|---|---|")
items = []
for cid in ORDER:
    r = by[cid]["P1"]; live = any(by[cid][p]["overall"] in ("PASS", "BORDERLINE") for p in ("P1", "P2", "P3"))
    for side, lab in (("london", "London"), ("melbourne", "Melbourne")):
        if r.get(f"{side}_status") == "BORDERLINE":
            items.append((not live, f"| {r['destination']} | {lab} | {f(r.get(side + '_total_h'))} | {r.get(side + '_routing')} ({r.get(side + '_flights')}) | {r.get(side + '_itinerary_type')} | {'yes' if live else 'no (fails another step)'} |"))
for _, s in sorted(items, key=lambda x: x[0]): A(s)

# ---- station-normal sensitivity ----
import math
from crit import judge
from climate import rh_from, heat_index_c
def num(x): return isinstance(x, (int, float))
def era5_climate(r):
    return judge(dict(tmax=r["tmax_c"], td_at_max=r["dewpoint_at_tmax_c"], hi=r["heat_index_c"], sun=r["sunshine_h"], wet_pct=r["wet_days_pct"]))
def station_climate(r):
    t = r["station_tmax_c"]; td = r["dewpoint_at_tmax_c"]
    hi = heat_index_c(t, min(100, rh_from(t, td)))
    v = dict(tmax=t, td_at_max=td, hi=hi,
             sun=r["station_sunshine_h"] if num(r.get("station_sunshine_h")) else r["sunshine_h"],
             wet_pct=r["station_wet_days_pct"] if num(r.get("station_wet_days_pct")) else r["wet_days_pct"])
    return judge(v) + (hi,)
def cls(o): return "FAIL" if o == "FAIL" else "OK"
A("\n## Where station data would change the climate verdict\n")
A("The climate verdicts above use ERA5, the primary source. This section re-runs the Step 3 climate test with the station normals from the Wikipedia weather boxes in place of ERA5, for every candidate that passed Steps 1 and 2.")
A("")
A("- **What is swapped.** The station's average high, sunshine and rain-day share are used. Where the station table has no sunshine or rain days, the ERA5 value is kept.")
A("- **What is kept.** Dew point stays at the ERA5 value, because most station tables have none.")
A("- **Heat index.** It is recalculated from the station high and the ERA5 dew point. It uses averaged inputs, not the per-day method, so treat it as indicative.")
A("- **Rain days.** Station rain-day thresholds vary (≥ 0.1, 0.2, 0.25, 0.5 or 1 mm, or ≥ 0.01 in), and some tables do not state one. Any threshold below 1 mm counts more days than the screen's rule, so the station share of wet days is an upper bound in those cases.")
A("- **Air quality.** The AQI rule is not part of this comparison; it is covered below.")
A("- **Status.** This is a sensitivity check. It does not change any verdict in the tables above or in the CSV.\n")
def srow(r, e, st):
    eo = e[2]; so = st[2]
    def sv(k): v = r.get(k); return f(v) if num(v) else "no data"
    return (f"| {r['destination']} | {r['period']} | {eo} | {so} | {f(r['tmax_c'])} → {f(r['station_tmax_c'])} | {f(r['sunshine_h'])} → {sv('station_sunshine_h')} | "
            f"{f(r['wet_days_pct'], 0)} → {sv('station_wet_days_pct') if not num(r.get('station_wet_days_pct')) else f(r['station_wet_days_pct'], 0)} ({r.get('station_raindays_threshold') or '–'}) | {f(r['heat_index_c'])} → {f(st[3])} | {r.get('station_name')} |")
HDR = ["| Destination | Period | ERA5 climate | With station normals | High °C | Sun h/day | Wet days % (station threshold) | Heat index °C | Station |", "|---|---|---|---|---|---|---|---|---|"]
up, down, shift = [], [], []
for cid in ORDER:
    for p in ("P1", "P2", "P3"):
        r = by[cid][p]
        if r.get("step1_travel") == "FAIL" or r.get("step2_advice") == "FAIL" or not num(r.get("station_tmax_c")): continue
        e = era5_climate(r); st = station_climate(r)
        if e[2] == st[2]: continue
        line = srow(r, e, st)
        if cls(e[2]) == "FAIL" and cls(st[2]) == "OK": up.append(line)
        elif cls(e[2]) == "OK" and cls(st[2]) == "FAIL": down.append(line)
        else: shift.append(line)
A("**Fails on ERA5, but passes or is borderline with station normals.** These are not on the shortlist, but they would be if the station figures are closer to the truth. Check them before you rule them out.\n")
L.extend(HDR); L.extend(up or ["| none |"]*1)
A(f"\n{len(up)} candidate-periods.\n")
A("**On the shortlist on ERA5, but fails with station normals.** These need a second look before you commit.\n")
L.extend(HDR); L.extend(down or ["| none |"])
A(f"\n{len(down)} candidate-periods.\n")
A("**Stays on the shortlist, but moves between PASS and BORDERLINE.**\n")
L.extend(HDR); L.extend(shift or ["| none |"])
A(f"\n{len(shift)} candidate-periods.\n")
A("**Station tables not found:** " + ", ".join(sorted({by[c]['P1']['destination'] for c in ORDER for p in ('P1','P2','P3') if by[c][p].get('step1_travel') != 'FAIL' and by[c][p].get('step2_advice') != 'FAIL' and not num(by[c][p].get('station_tmax_c'))})) + ".\n")
A("\n## Results over the air-quality limit\n")
A("Every result for a candidate that passed Steps 1 and 2, where the typical (mean) US AQI is above 150. Only Salalah P1 fails on air quality alone; the others also fail on climate.\n")
A("| Destination | Period | ERA5 climate verdict | Mean US AQI (CAMS, 2023–2026) | Days with peak AQI > 150 |")
A("|---|---|---|---|---|")
for cid in ORDER:
    for p in ("P1", "P2", "P3"):
        r = by[cid][p]
        if r.get("aqi_fail") and r.get("step1_travel") != "FAIL" and r.get("step2_advice") != "FAIL":
            e = era5_climate(r)
            A(f"| {r['destination']} | {p} | {e[2]} | {f(r.get('us_aqi_mean'), 0)} | {f(r.get('pct_days_aqi_max_over_150'), 0)}% |")
A("\nThe AQI is a CAMS model estimate. At Salalah and Aswan it is driven mostly by dust, and it varies widely between years (see Methods). Salalah in P1 would be on the shortlist apart from this rule.\n")
A(open("report_methods.md").read())
open(f"../screen_report{SUFFIX}.md", "w").write("\n".join(L))
print("written", len(L))
