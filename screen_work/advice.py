import json
SLUG = {"United Arab Emirates":"united-arab-emirates","Qatar":"qatar","Oman":"oman","Saudi Arabia":"saudi-arabia","Jordan":"jordan","Israel":"israel",
"Lebanon":"lebanon","Egypt":"egypt","Cyprus":"cyprus","Greece":"greece","Turkey":"turkey","Malta":"malta","Morocco":"morocco","Tunisia":"tunisia",
"Spain (Canary Islands)":"spain","Portugal":"portugal","Cape Verde":"cape-verde","Tanzania":"tanzania","Kenya":"kenya","Rwanda":"rwanda",
"South Africa":"south-africa","Botswana":"botswana","Zimbabwe / Zambia":"zimbabwe","Zimbabwe":"zimbabwe","Zambia":"zambia","Namibia":"namibia",
"Mozambique":"mozambique","Madagascar":"madagascar","Mauritius":"mauritius","France (Réunion)":"reunion","Seychelles":"seychelles","Maldives":"maldives",
"Sri Lanka":"sri-lanka","India":"india","Nepal":"nepal","Bhutan":"bhutan","Thailand":"thailand","Vietnam":"vietnam","Cambodia":"cambodia","Laos":"laos",
"Myanmar":"myanmar","Malaysia":"malaysia","Singapore":"singapore","Indonesia":"indonesia","Philippines":"philippines","Hong Kong (China)":"hong-kong",
"Taiwan":"taiwan","Japan":"japan","South Korea":"south-korea","China":"china","Mexico":"mexico","USA":"usa","Barbados":"barbados",
"Antigua and Barbuda":"antigua-and-barbuda","St Lucia":"st-lucia","Jamaica":"jamaica","Bahamas":"bahamas","Dominican Republic":"dominican-republic",
"Aruba (Netherlands)":"aruba","Cuba":"cuba","Turks and Caicos":"turks-and-caicos-islands","Costa Rica":"costa-rica","Australia":"australia","Fiji":"fiji",
"Uzbekistan":"uzbekistan","Georgia":"georgia","Armenia":"armenia","Azerbaijan":"azerbaijan","Kazakhstan":"kazakhstan","Italy":"italy","Spain":"spain",
"Croatia":"croatia","Montenegro":"montenegro","Albania":"albania","France":"france"}
SR_COUNTRY = {"Turkey":"Turkey (Türkiye)","Portugal":"Portugal (Madeira)","Cape Verde":"Cape Verde (Cabo Verde)","France (Réunion)":"France (Réunion)",
"Zimbabwe / Zambia":"Zimbabwe","Spain (Canary Islands)":"Spain (Canary Islands)"}
# FCDO area-specific verdicts, read from the 'warnings-and-insurance' part of each country's GOV.UK advice (content API, fetched 21 Dec 2026).
# Value: (level, note). level: "none" = no advice against travel for this area/route; "AABE" = all but essential; "AAT" = all travel.
FCDO_AREA = {
 "alula": ("AABE", "FCDO advises against all but essential travel to the rest of Saudi Arabia (all travel within 10km of Yemen border)."),
 "redsea_sa": ("AABE", "FCDO advises against all but essential travel to the rest of Saudi Arabia."),
 "beirut": ("AABE", "All-but-essential advice covers Route 51 from central Beirut to the airport and adjoining southern suburbs (all travel to some)."),
 "bagan": ("AABE", "Bagan is in Mandalay Region; FCDO advises against all but essential travel to Mandalay Region (all travel to the north of it)."),
 "varadero": ("AABE", "FCDO advises against all but essential travel to the whole of Cuba."),
 "dahab": ("none", "FCDO all-but-essential area in South Sinai excludes 'the coastal areas along the west and east of the peninsula' (Dahab is on the east coast)."),
 "sharm": ("none", "Outside FCDO advise-against areas (South Sinai coastal areas excepted)."),
 "zihuatanejo": ("none", "Guerrero is all-but-essential EXCEPT 'the town of Zihuatanejo/Ixtapa accessed by air'."),
 "kohchang": ("none", "FCDO all-but-essential zone is within 20km of the Thailand–Cambodia land border; Trat airport, Ao Thammachat pier and Koh Chang are 41–46 km from it (Natural Earth 1:10m boundary, own calculation), so outside it."),
 "djerba": ("none", "Djerba is in Medenine Governorate north of the C118, explicitly excluded from the 75km Libya-border advice."),
 "rwanda": ("none", "Only Rusizi District near the DRC border is all-but-essential; Musanze/Volcanoes NP not named."),
 "dharamshala": ("none", "Himachal Pradesh; FCDO advises against all travel to the neighbouring Union Territory of Jammu and Kashmir, not to Himachal Pradesh."),
 "shimla": ("none", "Himachal Pradesh; not in FCDO's Jammu and Kashmir, Pakistan-border or Manipur areas."),
 "jaisalmer": ("none", "FCDO advises against all travel within 10km of the India-Pakistan border; Jaisalmer city is well outside that strip."),
 "diani": ("none", "Kenya advice-against areas are the Somalia border counties and the coast north of the Galana River; Diani (Kwale) not included."),
}
def fcdo(c):
    slug = SLUG[c[2]]
    d = json.load(open(f"fcdo/{slug}.json"))
    st = d["details"].get("alert_status") or []
    upd = d.get("public_updated_at", "")[:10]
    if c[0] in FCDO_AREA:
        lv, note = FCDO_AREA[c[0]]
    elif "avoid_all_but_essential_travel_to_whole_country" in st or "avoid_all_travel_to_whole_country" in st:
        lv, note = "AABE", "Whole-country advice against travel."
    elif st:
        lv, note = "none", "Country has area-specific advice (" + ", ".join(st) + "); this area and its airport transfer route are not in it."
    else:
        lv, note = "none", "No FCDO advice against travel anywhere in the country."
    url = f"https://www.gov.uk/foreign-travel-advice/{slug}"
    return lv, note, upd, url
SR = {x["country"]: x for x in json.load(open("smartraveller.json"))}
def smartraveller(c):
    k = SR_COUNTRY.get(c[2], c[2])
    if k not in SR: return None, "no entry", "", "", ""
    x = SR[k]
    lvl, note = x.get("overall_level"), ""
    for a in x.get("areas", []):
        if a["area"] == c[1]: lvl, note = a.get("level"), a.get("note", "")
    return lvl, note, x.get("update_date", ""), "; ".join(x.get("sources", [])[:2]), x.get("confidence", "")
