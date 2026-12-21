import re, json, os, datetime as dt
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
import airportsdata
AP = airportsdata.load('IATA')
WD = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']

def _resolve(fetched_utc, wday, hhmm, iata):
    tz = ZoneInfo(AP[iata]['tz'])
    t = dt.datetime.strptime(hhmm, '%I:%M%p').time()
    base = fetched_utc.astimezone(tz).date()
    for off in range(-4, 5):
        d = base + dt.timedelta(days=off)
        if WD[d.weekday()] == wday:
            return dt.datetime.combine(d, t, tzinfo=tz)
    return None

def _cell(td):
    """returns (wday, time, airport) from a departure/arrival cell"""
    txt = ' '.join(td.get_text(' ').split())
    m = re.search(r'(\d{1,2}:\d{2}[AP]M)', txt)
    days = re.findall(r'\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b', txt)
    ap = re.findall(r'\b([A-Z0-9]{3})\b', txt)
    ap = [a for a in ap if a in AP and a not in ('GMT','BST','EST','CST','PST','PDT','EDT','CDT','MST','MDT','UTC','CET','EET','IST','JST','KST','HKT','SGT','WIB','PHT','SAST','EAT','CAT','WAT','HST','AST','NPT','BTT','AKST','CEST','EEST','WEST','WET')]
    return (days[0] if days else None, m.group(1) if m else None, ap[-1] if ap else None)

def parse(path):
    raw = open(path, encoding='utf-8').read()
    m = re.search(r'fetched (\S+) (\S+)->(\S+)', raw)
    fetched = dt.datetime.fromisoformat(m.group(1).replace('Z', '+00:00'))
    q_o, q_d = os.path.basename(path)[:-5].split('-')[:2]
    soup = BeautifulSoup(raw, 'html.parser')
    tbl = soup.find('table', id='Results')
    its = []
    if not tbl: return fetched, its
    cur = None
    for tr in tbl.find_all('tr', class_='ffinder-results-row'):
        cls = tr.get('class', [])
        tds = tr.find_all('td', recursive=False)
        airline = tds[0].get_text(' ', strip=True)
        ident = tds[1].get_text(' ', strip=True)
        status = tds[3].get_text(' ', strip=True)
        dep = _cell(tds[4]); arr = _cell(tds[6])
        conn = tds[7].get_text(' ', strip=True) if len(tds) > 7 else ''
        seg = dict(airline=airline, ident=ident, status=status, dep=dep, arr=arr, conn=conn)
        if 'ffinder-results-row-bordertop' in cls:
            cur = [seg]; its.append(cur)
        else:
            cur.append(seg)
    out = []
    for segs in its:
        first, last = segs[0], segs[-1]
        o_ap, d_ap = first['dep'][2] or q_o, last['arr'][2] or q_d
        if not (first['dep'][0] and first['dep'][1] and last['arr'][0] and last['arr'][1] and o_ap and d_ap):
            continue
        dep = _resolve(fetched, first['dep'][0], first['dep'][1], o_ap)
        arr = _resolve(fetched, last['arr'][0], last['arr'][1], d_ap)
        if not dep or not arr: continue
        mins = (arr - dep).total_seconds() / 60
        if mins < 0: mins += 7 * 1440
        if mins > 3 * 1440: continue
        via = [s['arr'][2] for s in segs[:-1]]
        lay = [s['conn'] for s in segs[1:]]
        out.append(dict(dep_utc=dep.astimezone(dt.timezone.utc).isoformat(), arr_utc=arr.astimezone(dt.timezone.utc).isoformat(), orig=o_ap, dest=d_ap, dep_local=dep.strftime('%a %H:%M'), arr_local=arr.strftime('%a %H:%M'),
                        minutes=int(round(mins)), via=via, layovers=lay,
                        flights=[s['ident'] for s in segs], airlines=sorted(set(s['airline'] for s in segs)),
                        stops=len(segs) - 1))
    return fetched, out

def best(path):
    fetched, its = parse(path)
    if not its: return fetched, None, 0
    return fetched, min(its, key=lambda x: x['minutes']), len(its)

if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        f, b, n = best(p)
        print(p, f, n, json.dumps(b))
