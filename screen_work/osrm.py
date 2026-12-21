import json, time, urllib.request, os, airportsdata
from candidates import C
AP = airportsdata.load('IATA')
out = json.load(open('osrm.json')) if os.path.exists('osrm.json') else {}
for c in C:
    for a in c[7]:
        k = f"{c[0]}|{a}"
        if k in out: continue
        lat, lon = AP[a]['lat'], AP[a]['lon']
        url = f"https://router.project-osrm.org/route/v1/driving/{lon},{lat};{c[5]},{c[4]}?overview=false"
        try:
            d = json.load(urllib.request.urlopen(url, timeout=30))
            r = d['routes'][0] if d.get('code') == 'Ok' and d.get('routes') else None
            snap = [w['distance'] for w in d.get('waypoints', [])]
            out[k] = dict(min=round(r['duration']/60) if r else None, km=round(r['distance']/1000,1) if r else None, snap_m=snap, code=d.get('code'))
        except Exception as e:
            out[k] = dict(min=None, err=str(e))
        print(k, out[k]); time.sleep(1.1)
json.dump(out, open('osrm.json','w'), indent=0)
