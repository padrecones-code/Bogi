import json, re, html, sys
def text(slug, part='warnings-and-insurance'):
    d = json.load(open(f'fcdo/{slug}.json'))
    for p in d['details'].get('parts', []):
        if p['slug'] == part:
            t = p['body'] if isinstance(p['body'], str) else ' '.join(x.get('content','') for x in p['body'])
            t = re.sub(r'<(li|p|h\d)[^>]*>', '\n', t); t = re.sub(r'<[^>]+>', '', t)
            return html.unescape(re.sub(r'\n\s*\n+', '\n', t))
    return ''
if __name__ == '__main__':
    for s in sys.argv[1:]:
        t = text(s)
        i = t.find('advises against')
        print('=====', s); print(t[max(0, i-200): i+2500] if i >= 0 else t[:800])
