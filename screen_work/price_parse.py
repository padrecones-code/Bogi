"""Read prices from the saved public pages in price_cache/. KAYAK: monthly median return fare. HotelsCombined: monthly averages and named hotels."""
import glob, json, os, re
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
num = lambda s: float(s.replace(",", ""))
def page(key):
    f = f"price_cache/{key}.json"
    return json.load(open(f)) if os.path.exists(f) else None
def monthly(h, *names):
    for n in names:
        for m in re.finditer(n, h):
            seg = h[m.start():m.start() + 6000]
            a = re.search(r'"labels":(\["Jan"[^\]]*\])', seg); b = re.search(r'"values":(\[[-\d.,null]*\])', seg)
            if a and b:
                v, l = json.loads(b[1]), json.loads(a[1])
                if len(v) == len(l): return dict(zip(l, v))
    return {}
def kayak(key):
    d = page(key)
    if not d: return None
    t, h = d.get("text", ""), d.get("html", ""); r = dict(key=key, status=d.get("status"), url=d["url"], final=d.get("final"), title=d.get("title"), checked=d["started"][:10], refused=d.get("refused", False), error=d.get("error"))
    m = re.search(r"typically range from (\D{0,3})([\d,]+) to \D{0,3}([\d,]+)", t); r["typ"] = (num(m[2]), num(m[3])) if m else None; r["cur"] = m[1].strip() if m else ""
    if not r["typ"]:
        m = re.search(r"Cheapest return flight\s+(\D{0,3})[\d,]+\s+Typical prices: \D{0,3}([\d,]+)-\D{0,3}([\d,]+)", t)
        if m: r["typ"], r["cur"] = (num(m[2]), num(m[3])), m[1].strip()
    m = re.search(r"average around \D{0,3}([\d,]+) return", t); r["avg12"] = num(m[1]) if m else None
    m = re.search(r"Cheapest return flight\s+\D{0,3}([\d,]+)", t); r["low"] = num(m[1]) if m else None
    r["month"] = monthly(h, "monthlyFlightPrice", "FLIGHTS_CHEAPEST_MONTH_INSIGHT")
    m = re.search(r"Last updated: (.+)", t); r["updated"] = m[1].strip() if m else ""
    return r
def hc(key):
    d = page(key)
    if not d: return None
    t, h = d.get("text", ""), d.get("html", ""); r = dict(key=key, status=d.get("status"), url=d["url"], final=d.get("final"), title=d.get("title"), checked=d["started"][:10], refused=d.get("refused", False), error=d.get("error"))
    r["month"] = monthly(h, "monthlyStayPrice"); m = re.search(r"updated on ([A-Z][a-z]+ \d+, \d{4})", h); r["updated"] = m[1] if m else ""
    hotels, stars = {}, {}
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: j = json.loads(m[1])
        except ValueError: continue
        for x in (j if isinstance(j, list) else [j]):
            if x.get("@type") not in ("Hotel", "LodgingBusiness", "Resort"): continue
            p = re.search(r"\$([\d,]+)", str(x.get("priceRange", ""))); n = " ".join(str(x.get("name", "")).split())
            stars[n] = int(x["starRating"]) if str(x.get("starRating", "")).isdigit() else None
            if p: hotels[n] = num(p[1])
    r["stars"] = stars
    r["hotels"] = hotels; r["fourstar_links"] = sorted(set(re.findall(r'/Place/[^"\s]*4-Star-Hotels\.4sr\.\d+\.ksp', h)))
    return r
if __name__ == "__main__":
    for f in sorted(glob.glob("price_cache/k_*.json")):
        r = kayak(os.path.basename(f)[:-5]); print(r["key"], r["status"], r["cur"], r["typ"], r["low"], {k: round(v) if v else v for k, v in r["month"].items() if k in ("Mar", "Apr", "May")}, "|", (r["title"] or "")[:60], "|", r["updated"], "REFUSED" if r["refused"] else "")
    for f in sorted(glob.glob("price_cache/h[ch]*.json")):
        r = hc(os.path.basename(f)[:-5]); print(r["key"], r["status"], {k: round(v) if v else v for k, v in r["month"].items() if k in ("Mar", "Apr", "May")}, len(r["hotels"]), "hotels |", (r["title"] or "")[:60], "|", r["updated"])
