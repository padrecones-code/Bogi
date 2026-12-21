import airportsdata
from candidates import C
AP = airportsdata.load('IATA')
SHORT = {"Eastern Mediterranean","Egypt","North-west Africa & Atlantic","Gulf & Middle East"}
pairs = set()
for c in C:
    for a in c[7]:
        for o in ["LHR","LGW"] + (["STN","LTN"] if c[3] in SHORT else []):
            pairs.add((o,a))
        pairs.add(("MEL",a))
missing = [a for p in pairs for a in p if not AP.get(a) or not AP[a]['icao']]
print('missing', set(missing))
with open('pairs_phase1.txt','w') as f:
    for o,d in sorted(pairs):
        if o in missing or d in missing: continue
        f.write(f"{AP[o]['icao']} {AP[d]['icao']} {o}-{d}\n")
print(len(pairs))
