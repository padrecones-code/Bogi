import json, re, os, sys, urllib.request, urllib.parse, urllib.error
def _raw(title):
    f = 'wiki_cache/' + re.sub(r'[^A-Za-z0-9]+', '_', title) + '.raw'
    if not os.path.exists(f):
        import time
        url = 'https://en.wikipedia.org/w/index.php?' + urllib.parse.urlencode(dict(title=title.replace(' ', '_'), action='raw'))
        req = urllib.request.Request(url, headers={'User-Agent': 'climate-screen-research/0.1 (one-off research script)'})
        for i in range(5):
            try:
                open(f, 'w').write(urllib.request.urlopen(req, timeout=30).read().decode('utf-8')); break
            except urllib.error.HTTPError as e:
                if e.code == 404: open(f, 'w').write(''); break
                if i == 4: raise
                time.sleep(10 * (i + 1))
    return open(f).read()

def wikitext(title):
    t = _raw(title); real = title
    for _ in range(3):
        m = re.match(r'\s*#REDIRECT\s*\[\[([^\]|#]+)', t, re.I)
        if not m: break
        real = m.group(1).strip(); t = _raw(real)
    if not re.search(r'\{\{\s*[Ww]eather box', t):
        for m in re.finditer(r'\{\{\s*([^{}|]*?[Ww]eather ?box[^{}|]*?)\s*[|}]', t):
            tt = _raw('Template:' + m.group(1).strip())
            if re.search(r'\{\{\s*[Ww]eather box', tt): t = t + '\n' + tt; break
    return t, None, real

def boxes(text):
    out = []
    for m in re.finditer(r'\{\{\s*[Ww]eather box', text):
        i = m.start(); depth = 0; j = i
        while j < len(text):
            if text.startswith('{{', j): depth += 1; j += 2; continue
            if text.startswith('}}', j):
                depth -= 1; j += 2
                if depth == 0: break
                continue
            j += 1
        out.append(text[i:j])
    return out

def num(v):
    v = re.sub(r'<ref.*?(</ref>|/>)', '', v, flags=re.S).replace('−', '-').replace('&minus;', '-').replace(',', '').strip()
    m = re.match(r'^-?\d+(\.\d+)?', v)
    return float(m.group(0)) if m else None

def parse_box(b):
    kv = {}
    for line in b.split('\n'):
        m = re.match(r'\s*\|\s*([^=|]+?)\s*=\s*(.*)$', line)
        if m: kv[m.group(1).strip()] = m.group(2).strip()
    loc = kv.get('location', '')
    def g(mon, key):
        for k in (f'{mon} {key}',):
            if k in kv: return num(kv[k])
        return None
    res = dict(location=re.sub(r'\[\[|\]\]', '', loc), source=re.sub(r'<ref.*?(</ref>|/>)', '', kv.get('source 1', '') + ' ' + kv.get('source 2', ''), flags=re.S)[:300],
               raindays_unit=kv.get('unit precipitation days', '') or kv.get('unit rain days', ''))
    for mon in ('Feb', 'Mar', 'Apr', 'May', 'Jun'):
        hi = g(mon, 'high C')
        if hi is None and g(mon, 'high F') is not None: hi = round((g(mon, 'high F') - 32) * 5 / 9, 1)
        lo = g(mon, 'low C')
        if lo is None and g(mon, 'low F') is not None: lo = round((g(mon, 'low F') - 32) * 5 / 9, 1)
        res[mon] = dict(high=hi, low=lo, sun=g(mon, 'sun'), d_sun=g(mon, 'd sun'),
                        precip_days=g(mon, 'precipitation days') if g(mon, 'precipitation days') is not None else g(mon, 'rain days'),
                        dew=g(mon, 'dew point C'), humidity=g(mon, 'humidity'))
    return res

def get(title, pick=0):
    t, rev, real = wikitext(title)
    bs = [parse_box(b) for b in boxes(t)]
    return dict(title=real, revid=rev, boxes=bs)

if __name__ == '__main__':
    r = get(sys.argv[1])
    print(r['title'], r['revid'], len(r['boxes']))
    for b in r['boxes']: print(json.dumps(b)[:700])
