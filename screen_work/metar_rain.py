"""Observed rain at airports: METAR present-weather codes from the Iowa Environmental Mesonet, 21 Mar-31 May, 2012-2025. Cached in metar_cache/."""
import os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
# place id -> nearest airport with usable reports. Left out: Mysuru (Kabini) and Pilanesberg, which report almost no rain in any year
AP = dict(kathmandu="VNKT", pokhara="VNPK", dharamshala="VIGG", shimla="VISM", xian="ZLXY", kyoto="RJOO", rome="LIRF", shanghai="ZSSS",
          mauritius_nw="FIMP", taipei="RCSS", samui="VTSM", durban="FALE", vicfalls="FVFA", tbilisi="UGTB", yerevan="UDYZ", samarkand="UTSS",
          dalat="VVDL", montenegro="LYTV", tarangire="HTKJ", bali="WADD", phuket="VTSP", danang="VVDN", singapore="WSSS", maldives_male="VRMM", goa="VOGO",
          zanzibar="HTZA", chiangmai="VTCC", tokyo="RJTT", setouchi="RJOT", kyushu="RJFT", abruzzo="LIBP", tuscany="LIRQ", corfu="LGKR", split="LDSP",
          kruger="FAKN", athens="LGAV", heraklion="LGIR", beijing="ZBAA", srilanka_sw="VCBI", kerala="VOTV", vilanculos="FQVL", granada="LEGR", tunis="DTTA", cappadocia="LTAU")
FIRST = 2012  # the archive holds no weather codes before late 2011, so earlier years would all look dry
def fetch(a):
    s, y = a; f = f"metar_cache/{s}_{y}.csv"
    if os.path.exists(f): return 0
    u = (f"https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station={s}&data=wxcodes&year1={y}&month1=3&day1=20&year2={y}&month2=6&day2=2"
         "&tz=Etc/UTC&format=onlycomma&latlon=no&missing=M&trace=T&report_type=3&report_type=4")
    for k in range(4):
        try:
            t = urllib.request.urlopen(u, timeout=90).read().decode()
            if not t.startswith("station,valid"): raise ValueError(t[:80])
            open(f + ".tmp", "w").write(t); os.replace(f + ".tmp", f); return 1
        except Exception as e:
            err = e; time.sleep(4 * (k + 1))
    print("failed", s, y, repr(err)[:100], flush=True); return 0
if __name__ == "__main__":
    os.makedirs("metar_cache", exist_ok=True)
    want = [AP.get(x, x) for x in sys.argv[1:]] or sorted(set(AP.values()))
    todo = [(s, y) for y in range(2025, FIRST - 1, -1) for s in want]
    with ThreadPoolExecutor(4) as ex: n = sum(ex.map(fetch, todo))
    print("fetched", n, "of", len(todo))
