import json, time
from wiki_map import W
import wiki_climate as wc
out = {}
for k, t in W.items():
    try:
        r = wc.get(t)
        out[k] = r
        print(k, r['title'], len(r['boxes']), [ (b['location'][:40], b['Apr']['high'], b['Apr']['sun'], b['Apr']['precip_days']) for b in r['boxes'][:2]])
    except Exception as e:
        out[k] = {'error': str(e)}; print(k, 'ERR', e)
    time.sleep(4)
json.dump(out, open('wiki.json', 'w'), indent=0)
