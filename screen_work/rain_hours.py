"""Hourly ERA5 rain (Open-Meteo) for the three periods, 2006-2025. Downloads to om_rain/. Usage: python3 rain_hours.py id [id ...]"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from climate import get, YEARS, PER
import candidates, candidates_extra
ALL = {c[0]: c for L in (candidates.C, getattr(candidates_extra, "C2", []), getattr(candidates_extra, "C3", [])) for c in L}
def fetch(a):
    i, y, p = a; f = f"om_rain/{i}_{y}_{p}.json"
    if os.path.exists(f): return
    c = ALL[i]
    d = get(f"https://archive-api.open-meteo.com/v1/archive?latitude={c[4]}&longitude={c[5]}&start_date={y}-{PER[p][0]}&end_date={y}-{PER[p][1]}&hourly=precipitation&timezone=auto&models=era5")
    json.dump(dict(time=d["hourly"]["time"], pr=d["hourly"]["precipitation"]), open(f + ".tmp", "w")); os.replace(f + ".tmp", f)
if __name__ == "__main__":
    os.makedirs("om_rain", exist_ok=True)
    todo = [(i, y, p) for i in sys.argv[1:] for y in YEARS for p in PER]
    with ThreadPoolExecutor(8) as ex: list(ex.map(fetch, todo))
    print("done", len(todo))
