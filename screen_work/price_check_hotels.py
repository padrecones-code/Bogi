"""Compares every hotel price used with the page it came from: the page's own data block for that exact hotel, and the visible card where there is one."""
import glob, html, json, re
from price_build import rows
S, P = {}, {}
for x in rows():
    for h in x["H"]["list"]:
        if not h["dated"]: S[h["name"], h["url"]] = round(h["usd"])
for f in glob.glob("price_cache/h*.json"):
    d = json.load(open(f)); P.setdefault(d.get("final") or d["url"], []).append(d)
def walk(o):
    if isinstance(o, dict):
        if "priceRange" in o and "name" in o: yield html.unescape(o["name"]), o["priceRange"]
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
data = seen = 0; bad = []
for (n, u), p in S.items():
    raw, vis = set(), set()
    for d in P[u]:
        for b in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', d["html"], re.S):
            try: J = json.loads(b)
            except ValueError: continue
            raw |= {int(re.sub(r"\D", "", q)) for m, q in walk(J) if re.sub(r",? (by IHG|by Ihg|an IHG Hotel)$", "", m.strip(), flags=re.I) == n or m.strip() == n if re.sub(r"\D", "", q)}
        t = " ".join(d["text"].split())
        for m in re.finditer(re.escape(f"{n} {n} ") + r"((?:(?!View deal|\$).){0,700})\$([\d,]+)(?: Avg\. per night)? View deal", t): vis.add(int(m[2].replace(",", "")))
    data += raw == {p}; seen += p in vis
    if raw != {p} or (vis and vis != {p}): bad.append((n, "used", p, "page data", sorted(raw), "visible", sorted(vis)))
print(len(S), "hotel prices; equal to the page's own data for that hotel:", data, "| also visible on the page as text:", seen)
for b in bad: print("  LOOK", *b)
