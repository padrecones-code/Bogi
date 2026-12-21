import json, urllib.request, time, sys
slugs = """united-arab-emirates qatar oman saudi-arabia jordan israel lebanon egypt cyprus greece turkey malta morocco tunisia spain portugal cape-verde tanzania kenya rwanda south-africa botswana zimbabwe zambia namibia mozambique madagascar mauritius reunion france seychelles maldives sri-lanka india nepal bhutan thailand vietnam cambodia laos myanmar malaysia singapore indonesia philippines hong-kong taiwan japan south-korea china mexico usa barbados antigua-and-barbuda st-lucia jamaica bahamas dominican-republic aruba cuba turks-and-caicos-islands costa-rica australia fiji""".split()
for s in slugs:
    try:
        d = json.load(urllib.request.urlopen(f"https://www.gov.uk/api/content/foreign-travel-advice/{s}", timeout=30))
        json.dump(d, open(f"fcdo/{s}.json", "w"))
        det = d.get('details', {})
        print(s, d.get('public_updated_at'), det.get('alert_status'), [p.get('slug') for p in det.get('parts', [])][:3])
    except Exception as e:
        print(s, 'ERR', e)
    time.sleep(0.3)
