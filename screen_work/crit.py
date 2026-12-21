def judge(v):
    """v: dict with tmax, td_at_max, hi, sun, wet_pct -> per-criterion status, n_borderline, overall"""
    def rng(x, lo, hi, tol):
        if lo <= x <= hi: return "PASS"
        if lo - tol <= x < lo or hi < x <= hi + tol: return "BORDERLINE"
        return "FAIL"
    s = dict(tmax=rng(v["tmax"], 26, 32, 1),
             dew=rng(v["td_at_max"], -99, 20, 1),
             hi=rng(v["hi"], -99, 34, 1),
             sun=rng(v["sun"], 7, 99, 1),
             wet=rng(v["wet_pct"], 0, 25, 5))
    nb = sum(1 for x in s.values() if x == "BORDERLINE")
    if any(x == "FAIL" for x in s.values()) or nb >= 2: o = "FAIL"
    elif nb == 1: o = "BORDERLINE"
    else: o = "PASS"
    return s, nb, o
