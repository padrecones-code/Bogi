"""Places to price: shortlist plus the 13 results pending the rain rule, with the gateway airport used from each city."""
import csv, re
EXTRA = {("pilanesberg","P1"),("munnar","P1"),("dharamshala","P2"),("kabini","P2"),("kathmandu","P2"),("rome","P3"),("dharamshala","P3"),("mauritius_nw","P3"),("mauritius_e","P3"),("pokhara","P1"),("pokhara","P2"),("durban","P2"),("kathmandu","P3")}
DATES = {"P1": ("2027-03-22", "2027-04-02"), "P2": ("2027-04-18", "2027-04-29"), "P3": ("2027-05-19", "2027-05-30")}
gw = lambda s: re.findall(r"\b[A-Z]{3}\b", s.split(" + ")[0])[-1]
def load():
    out = []
    for r in csv.DictReader(open("../screen_results_26h.csv")):
        p = r["period"][:2]; listed = r["round2_verdict"] in ("PASS", "BORDERLINE")
        if listed or (r["id"], p) in EXTRA:
            out.append(dict(r, p=p, pending=not listed, gw={"LON": gw(r["london_routing"]), "MEL": gw(r["melbourne_routing"])}))
    assert len(out) == 96 and len({r["id"] for r in out}) == 63
    return out
