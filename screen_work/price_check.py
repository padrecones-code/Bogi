"""Checks ../prices_2027.csv against the saved pages without using the parser: row counts, totals, links, search spacing, and every monthly fare and hotel price re-read from the raw pages."""
import base64, csv, json, re
from datetime import datetime as D
R = list(csv.DictReader(open("../prices_2027.csv"))); A, U = 1.9723, 1.2786
pg = lambda k: json.load(open(f"price_cache/{k}.json"))
assert len(R) == 96 and len({r["place"] for r in R}) == 63 and sum(r["status"] == "pending the rain rule" for r in R) == 13; print("96 rows, 63 places, 13 pending")
assert not [r["place"] for r in R for k, v in r.items() if v == "" and k not in ("light_aircraft_usd_return_per_person", "light_aircraft_source", "hotel_note", "transfer_from_airport_not_priced")]; print("no blank cells where a value is expected")
bad = 0
for r in R:
    n = (D.fromisoformat(r["return"]) - D.fromisoformat(r["depart"])).days; assert n == 11
    g = float(r["london_fare_gbp"]) + float(r["melbourne_fare_aud"]) / A + n * float(r["hotel_estimate_gbp_per_night"]) + 2 * float(r["light_aircraft_usd_return_per_person"] or 0) / U
    bad += abs(g - float(r["total_for_two_gbp"])) > 7 or abs(float(r["total_for_two_gbp"]) * A - float(r["total_for_two_aud"])) > 2
    for s in ("london", "melbourne"):
        q = json.loads(base64.b64decode(r["ita_link_" + s].split("search=")[1])); z = q["slices"][0]
        assert z["origin"] == [{"london": "LON", "melbourne": "MEL"}[s]] and z["dest"] == [r[s + "_airport_to"]] and z["dates"]["departureDate"] == r["depart"] and z["dates"]["returnDate"] == r["return"] and z["ext"] == z["extRet"] == "MAXCONNECT 3:00"
print("totals that don't add up:", bad, "| 192 ITA links carry the right airports, dates and 3-hour limit")
L = list(csv.reader(open("price_cache/log.csv"))); t = lambda s: D.fromisoformat(s.replace("Z", "+00:00"))
gap = [(t(b[0]) - t(a[1])).total_seconds() for a, b in zip(L, L[1:])]; st = [(t(b[0]) - t(a[0])).total_seconds() for a, b in zip(L, L[1:])]
print(len(L), "page visits; shortest gap from the end of one to the start of the next", min(gap), "s; start to start", min(st), "s; refused:", [x[3] for x in L if x[5] == "REFUSED"])
ok = tot = 0; M = {"03": 2, "04": 3, "05": 4}
def arr(k):
    h = pg(k)["html"]; i = h.index('"monthlyFlightPrice"') if '"monthlyFlightPrice"' in h else h.index("FLIGHTS_CHEAPEST_MONTH_INSIGHT"); return json.loads("[" + re.search(r'"values":\[([^\]]*)\]', h[i:])[1] + "]")
F = [(r, s) for r in R for s in ("london", "melbourne") if r[s + "_fare_basis"].startswith("median")]
for r, s in F:
    k = f"k_{'LON' if s == 'london' else 'MEL'}_{r[s + '_airport_to']}"; v = arr(k)[M[r["depart"][5:7]]]; c = r["london_fare_gbp"] if s == "london" else r["melbourne_fare_aud"]; tot += 1; ok += round(v) == int(c)
    if round(v) != int(c): print("  fare WRONG", k, r["depart"][5:7], round(v), c)
print(ok, "of", tot, "monthly fares matched")
import price_check_hotels
