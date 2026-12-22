"""Builds ../prices_2027.csv: one row per place and period, with fares, hotel prices, a rough total for two, stopover status and ITA links.
Every number comes from a page saved in price_cache/ (addresses and dates are written to the CSV). Run: python3 price_build.py"""
import csv, json, re
from datetime import date, timedelta
from price_places import load, DATES
from price_parse import kayak, hc, page
from ita_link import link
from price_hotels import HOTELS

# European Central Bank rates for 21 Dec 2026, via frankfurter.dev
FX_URL = "https://api.frankfurter.dev/v1/latest?base=GBP&symbols=AUD,GBP,USD,EUR,ZAR,INR"
PER_GBP = {"GBP": 1.0, "AUD": 1.9723, "USD": 1.2786, "ZAR": 22.667, "INR": 118.11}
conv = lambda x, a, b: x / PER_GBP[a] * PER_GBP[b]
MONTH = {"P1": "Mar", "P2": "Apr", "P3": "May"}; WORD = {"Mar": "March", "Apr": "April", "May": "May"}
NIGHTS = 11
CUR = {"www.kayak.co.uk": "GBP", "www.kayak.com.au": "AUD", "www.kayak.com": "USD", "www.kayak.co.in": "INR"}
# no KAYAK page for the whole journey: price to the hub plus a page for the second flight
JOIN = {("MEL", "BBK"): ("k_MEL_JNB", "k2_JNB_BBK"), ("MEL", "MQP"): ("k_MEL_JNB", "k2_JNB_MQP"), ("MEL", "VNX"): ("k_MEL_JNB", "k2_JNB_VNX"),
        ("MEL", "ASW"): ("k_MEL_CAI", "k2_CAI_ASW"), ("MEL", "HRG"): ("k_MEL_CAI", "k2_CAI_HRG"), ("MEL", "LXR"): ("k_MEL_CAI", "k2_CAI_LXR"),
        ("MEL", "JLR"): ("k_MEL_DEL", "k2_DEL_JLR"), ("LON", "JLR"): ("k_LON_DEL", "k2_DEL_JLR"), ("MEL", "UDR"): ("k_MEL_DEL", "k2_DEL_UDR"),
        ("MEL", "JDH"): ("k_MEL_DEL", "k2_DEL_JDH"), ("MEL", "DHM"): ("k_MEL_DEL", "k_DEL_DHM"), ("MEL", "HER"): ("k_MEL_ATH", "k2_ATH_HER")}
WIDE = {("MEL", "TUN"): "k2_AU_TUN"}  # only an all-Australia page exists

def one(key, m):
    """(amount, currency, kind, typical range) from one route page"""
    r = kayak(key)
    if not r or r["status"] != 200 or r["refused"]: return None
    c = CUR[(r["final"] or r["url"]).split("/")[2]]; t = r["typ"]; v = r["month"].get(m)
    if v: return v, c, "month", t, r
    if r["avg12"]: return r["avg12"], c, "year", t, r
    if t: return sum(t) / 2, c, "range", t, r
    return None

def fare(side, gw, p):
    m = MONTH[p]; home = {"LON": "GBP", "MEL": "AUD"}[side]; out = dict(cur=home, amount=None, basis="no data", grade="", lo=None, hi=None, urls=[], checked="")
    parts, kind = [one(f"k_{side}_{gw}", m)], "direct"
    if not parts[0]:
        if (side, gw) in JOIN: parts, kind = [one(k, m) for k in JOIN[side, gw]], "join"
        elif (side, gw) in WIDE: parts, kind = [one(WIDE[side, gw], m)], "wide"
    if not all(parts): return dict(out, basis="no data: no usable KAYAK page for this route")
    f = lambda x, c: conv(x, c, home)
    out["amount"] = sum(f(x[0], x[1]) for x in parts); out["urls"] = [x[4]["final"] or x[4]["url"] for x in parts]; out["checked"] = max(x[4]["checked"] for x in parts)
    if all(x[3] for x in parts): out["lo"], out["hi"] = (sum(f(x[3][i], x[1]) for x in parts) for i in (0, 1))
    name = {"month": f"median return fare for {WORD[m]}, last 12 months of KAYAK searches", "range": "middle of KAYAK's typical range for the whole year (no monthly figure)", "year": "KAYAK average for the last 12 months (no monthly figure)"}
    if kind == "direct":
        k = parts[0][2]; out["basis"] = name[k]; inside = k == "month" and out["lo"] and out["lo"] * 0.9 <= out["amount"] <= out["hi"] * 1.1
        out["grade"] = "fair" if inside else "rough"; out["kind"] = "month" if k == "month" else "year"
        if k == "month" and not inside: out["basis"] += "; outside KAYAK's own typical range, so probably few searches"; out["kind"] = "odd"
    elif kind == "join":
        out["grade"], out["kind"] = "weak", "join"; out["basis"] = f"two fares added: {'; then '.join(name[x[2]] + ' (' + (x[4]['final'] or x[4]['url']).split('/')[-1].split('?')[0] + ' via ' + (x[4]['final'] or '').split('/')[-2] + ')' for x in parts)}"
    else: out["grade"], out["kind"] = "weak", "wide"; out["basis"] = "from anywhere in Australia, not Melbourne: " + name[parts[0][2]]
    return out

def nights(p):
    d = date.fromisoformat(DATES[p][0]); return [d + timedelta(i) for i in range(NIGHTS)]
def lodge(key, p):
    """average nightly price for two in USD from a dated season table"""
    t = " ".join(page(key)["text"].split()); sea = re.findall(r"(\d\d \w{3} \d{4}) - (\d\d \w{3} \d{4}) from (\$|R)([\d,]+) per (unit|person)", t); from datetime import datetime as D
    q = lambda s: D.strptime(s, "%d %b %Y").date(); tot = []
    for n in nights(p):
        hit = [(c, float(x.replace(",", "")) * (2 if u == "person" else 1)) for a, b, c, x, u in sea if q(a) <= n <= q(b)]
        assert len(hit) == 1, (key, n, hit); tot.append(conv(hit[0][1], {"$": "USD", "R": "ZAR"}[hit[0][0]], "USD"))
    return sum(tot) / len(tot)
def season(key, p):
    """month average / December-January average for all hotels in the place, kept between 0.8 and 1.6"""
    r = hc(key) if key else None; M = r["month"] if r else {}; w = [M[x] for x in ("Dec", "Jan") if M.get(x)]; v = M.get(MONTH[p])
    if not w or not v: return None, None
    raw = v / (sum(w) / len(w)); return raw, min(1.6, max(0.8, raw))

def hotel(pid, p):
    H = HOTELS[pid]; L = []
    for key, name, note in H["list"]:
        d = page(key)
        if key.startswith("l_"): L.append(dict(name=name, usd=lodge(key, p), stars=None, note=note, dated=True, url=d["url"], checked=d["started"][:10])); continue
        r = hc(key); full = [n for n in r["hotels"] if n.startswith(name)]
        assert len(full) == 1 and r["hotels"][full[0]] > 0, (pid, key, name, full)
        L.append(dict(name=re.sub(r"\s*-?\s*(By|by) IHG.*$", "", full[0]), usd=r["hotels"][full[0]], stars=r["stars"][full[0]], note=note, dated=False, url=r["final"] or r["url"], checked=r["checked"]))
    dated = all(h["dated"] for h in L); assert dated or not any(h["dated"] for h in L), pid
    raw, fac = (1, 1) if dated else season(H.get("month"), p)
    q = [h["usd"] for h in L]; mean = sum(q) / len(q)
    if dated: basis, g = "published 2027 rates for these nights", "fair"
    elif fac is None: basis, g = "recent average price, not adjusted for the season (no monthly figures for this place)", "weak" if len(L) < 2 else "rough"
    else:
        capped = raw != fac; basis = f"recent average price x {fac:.2f} for {WORD[MONTH[p]]}" + (f" (the site's figures give {raw:.2f}; I limited it to 0.8-1.6)" if capped else "")
        g = "weak" if len(L) < 2 else "rough" if capped or H.get("local") else "fair"
    return dict(list=L, usd=mean * (fac or 1), qlo=min(q), qhi=max(q), raw=raw, fac=fac, basis=basis, grade=g, dated=dated, meals=H.get("meals", ""), note=H.get("why", ""))

# light-aircraft flights the safari routes need on top of the main ticket: US$ return for one person
EXTRA = {"mara": (471, "Nairobi Wilson to Masai Mara, published return fare including taxes", "https://www.masaimara.com/flights-to-masai-mara.php"),
         "serengeti": (690, "Kilimanjaro to Seronera, two one-way fares at the middle of KAYAK's typical US$332-358", "https://www.kayak.com/flight-routes/Arusha-Kilimanjaro-JRO/Seronera-SEU")}
CHK, ALT = json.load(open("stopover_check.json")), json.load(open("stopover_alternatives.json"))
def stop(pid, side):
    """(status, text) for an outbound journey with no wait over 3 hours"""
    a = ALT.get(pid)
    if a and a["side"] == side:
        if a["ok"]: return "yes, not the fastest", f"{a['route']}, waits {' and '.join(str(x) for x in a['stopovers_h'])} h, {a['total_h']} h door to door"
        return "none found within the travel limit", f"nearest: {a['route']}, {a['total_h']} h door to door" if a["route"] else "no route found"
    w = CHK[pid][side]["within3h"]; L = w["layovers_h"]
    return "yes", f"{w['route']}, " + ("direct" if not L else "wait" + ("s " if len(L) > 1 else " ") + " and ".join(str(x) for x in L) + " h") + f", {w['total_h']} h door to door"

def rows():
    out = []
    for r in load():
        p, i = r["p"], r["id"]; a, b = DATES[p]; L, M, H = fare("LON", r["gw"]["LON"], p), fare("MEL", r["gw"]["MEL"], p), hotel(i, p)
        tot = None if L["amount"] is None or M["amount"] is None else L["amount"] + conv(M["amount"], "AUD", "GBP") + conv(H["usd"], "USD", "GBP") * NIGHTS + conv(2 * EXTRA.get(i, (0,))[0], "USD", "GBP")
        out.append(dict(r=r, id=i, p=p, a=a, b=b, L=L, M=M, H=H, X=EXTRA.get(i), gbp=tot, aud=None if tot is None else tot * PER_GBP["AUD"], sL=stop(i, "LON"), sM=stop(i, "MEL"), iL=link("LON", r["gw"]["LON"], a, b), iM=link("MEL", r["gw"]["MEL"], a, b)))
    return out
def main():
    R = rows(); n = lambda x: "no data" if x is None else round(x); w = csv.writer(open("../prices_2027.csv", "w", newline=""))
    w.writerow("period,depart,return,nights,place,country,region,status,london_airport_to,london_fare_gbp,london_fare_basis,london_fare_confidence,london_typical_low_gbp,london_typical_high_gbp,london_fare_source,melbourne_airport_to,melbourne_fare_aud,melbourne_fare_basis,melbourne_fare_confidence,melbourne_typical_low_aud,melbourne_typical_high_aud,melbourne_fare_source,light_aircraft_usd_return_per_person,light_aircraft_source,transfer_from_airport_not_priced,hotels_quoted_price_usd,hotel_quoted_low_aud,hotel_quoted_high_aud,hotel_quoted_low_gbp,hotel_quoted_high_gbp,hotel_estimate_aud_per_night,hotel_estimate_gbp_per_night,hotel_basis,hotel_confidence,hotel_includes,hotel_note,hotel_source,total_for_two_aud,total_for_two_gbp,london_3h_rule_outbound,london_3h_route,melbourne_3h_rule_outbound,melbourne_3h_route,ita_link_london,ita_link_melbourne,pages_read,exchange_rate_source".split(","))
    for x in R:
        r, L, M, H = x["r"], x["L"], x["M"], x["H"]; tr = lambda s: f"{r[s + '_routing'].split(' + ', 1)[1]} ({r[s + '_transfer_h']} h)" if " + " in r[s + "_routing"] else ""
        t = tr("london") if tr("london") == tr("melbourne") else f"from London route: {tr('london')}; from Melbourne route: {tr('melbourne')}"
        w.writerow([r["period_dates"], x["a"], x["b"], NIGHTS, r["destination"], r["country"], r["region"], "pending the rain rule" if r["pending"] else {"PASS": "pass", "BORDERLINE": "borderline"}[r["round2_verdict"]],
            r["gw"]["LON"], n(L["amount"]), L["basis"], L["grade"], n(L["lo"]), n(L["hi"]), " ".join(L["urls"]), r["gw"]["MEL"], n(M["amount"]), M["basis"], M["grade"], n(M["lo"]), n(M["hi"]), " ".join(M["urls"]), x["X"][0] if x["X"] else "", f"{x['X'][1]}: {x['X'][2]}" if x["X"] else "", t,
            "; ".join(f"{h['name']} {'(' + str(h['stars']) + '-star) ' if h['stars'] else ''}{round(h['usd'])}{' [' + h['note'] + ']' if h['note'] else ''}" for h in H["list"]), *(n(conv(H[k], "USD", c)) for c in ("AUD", "GBP") for k in ("qlo", "qhi")), n(conv(H["usd"], "USD", "AUD")), n(conv(H["usd"], "USD", "GBP")), H["basis"], H["grade"], H["meals"] or "room only or breakfast; not stated", H["note"], " ".join(dict.fromkeys(h["url"] for h in H["list"])),
            n(x["aud"]), n(x["gbp"]), x["sL"][0], x["sL"][1], x["sM"][0], x["sM"][1], x["iL"], x["iM"], max([L["checked"], M["checked"]] + [h["checked"] for h in H["list"]]), FX_URL])
    print(len(R), "rows;", sum(x["gbp"] is None for x in R), "without a total")
if __name__ == "__main__": main()
