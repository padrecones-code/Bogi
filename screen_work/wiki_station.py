import json, time, sys
from wiki_map import W
import wiki_climate as wc
ids = sys.argv[2:] if len(sys.argv) > 2 else json.load(open("step2_survivors.json"))
out = json.load(open("wiki_station.json")) if len(sys.argv) > 1 and sys.argv[1] == "keep" else {}
def ok(b): return all(b[m]["high"] is not None for m in ("Mar", "Apr", "May"))
for cid in ids:
    if cid in out and out[cid].get("box"): continue
    t = W.get(cid)
    if not t: out[cid] = {"note": "no Wikipedia page mapped"}; continue
    try:
        r = wc.get(t)
        bs = [b for b in r["boxes"] if ok(b)]
        # prefer a box that has sunshine and rain days
        bs.sort(key=lambda b: -(sum(1 for m in ("Mar", "Apr", "May") for k in ("sun", "precip_days", "d_sun") if b[m][k] is not None)))
        out[cid] = {"title": r["title"], "box": bs[0] if bs else None, "n_boxes": len(r["boxes"]), "note": "" if bs else "page has no usable weather box"}
        print(cid, r["title"], (bs[0]["location"][:50], bs[0]["Apr"]) if bs else "NO BOX")
    except Exception as e:
        out[cid] = {"note": f"fetch error: {e}"}; print(cid, "ERR", e)
    time.sleep(0.7)
json.dump(out, open("wiki_station.json", "w"), indent=0)
