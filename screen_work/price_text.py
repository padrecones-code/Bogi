"""Wording for the price report. Numbers are taken from the rows wherever a row holds them."""
import html
e = html.escape
near = lambda x, n: int(x / n + 0.5) * n
NAME = {"P1": "Easter", "P2": "Late April", "P3": "Late May"}
short = {"chobe": "Chobe", "vicfalls": "Victoria Falls", "vilanculos": "Vilanculos", "jebelakhdar": "Jebel Akhdar", "waterberg": "Waterberg", "winelands": "Cape Winelands", "xian": "Xi'an", "mountabu": "Mount Abu", "corbett": "Corbett", "munnar": "Munnar", "serengeti": "Serengeti", "pokhara": "Pokhara", "pilanesberg": "Pilanesberg", "abudhabi": "Abu Dhabi", "granada": "Granada", "hurghada": "Hurghada", "sharm": "Sharm el-Sheikh", "mani": "Kalamata", "liwa": "Liwa", "rak": "Ras Al Khaimah", "kruger": "Kruger", "beijing": "Beijing", "cairo": "Cairo"}
nm = lambda x: short.get(x["id"], x["r"]["destination"].split(" (")[0].split(" / ")[0])
A = lambda x: f"A${near(x, 100):,}"; G = lambda x: f"£{near(x, 50):,}"
def text(R, seen):
    g = {(x["id"], x["p"]): x for x in R}; T = {}
    ends = ""
    for p in ("P1", "P2", "P3"):
        L = sorted((x for x in R if x["p"] == p), key=lambda x: x["aud"]); f = lambda xs: ", ".join(f"{e(nm(x))} {A(x['aud'])}" for x in xs)
        mid = L[len(L) // 2]["aud"] if len(L) % 2 else (L[len(L) // 2 - 1]["aud"] + L[len(L) // 2]["aud"]) / 2
        ends += f"<tr><td><b>{NAME[p]}</b></td><td>{len(L)}</td><td>{f(L[:5])}</td><td>{A(mid)}</td><td>{f(L[-5:][::-1])}</td></tr>"
    F = [x[s] for x in R for s in "LM"]; n = lambda k: sum(x["kind"] == k for x in F); hg = lambda k: sum(x["H"]["grade"] == k for x in R)
    T["top"] = f"""<div class="key"><h3>Read this first</h3><div class="two"><ul>
<li><b>None of these is a live quote for your dates.</b> They show roughly what each trip costs. Expect the real price to differ, sometimes by a lot.</li>
<li><b>ITA Matrix didn't work.</b> The search page opened here but never finished loading results. Flight prices come from KAYAK instead. Each row has two ITA links with the dates and the 3-hour stopover limit already filled in, so you can run the real search yourself.</li>
</ul><ul><li><b>The flight prices don't follow the 3-hour stopover rule.</b> KAYAK's figures mix every kind of ticket, including slow ones with long waits. Tickets that keep to the rule may cost more.</li>
<li><b>Easter flights may well cost more than shown.</b> The March figures come from 2026, when Easter was a week later (5 April, against 28 March in 2027).</li>
<li><b>The totals leave out</b> airport transfers, checked bags, visas, park fees, activities and, except at safari lodges, food.</li></ul></div></div>
<h3>The range at a glance</h3><table class="t"><colgroup><col style="width:9%"><col style="width:7%"><col style="width:37%"><col style="width:8%"><col style="width:39%"></colgroup><thead><tr><th>When</th><th>Options</th><th>Five lowest totals for two</th><th>Middle</th><th>Five highest totals for two</th></tr></thead><tbody>{ends}</tbody></table>
<p style="margin-top:2.5mm">This compares cost only and isn't a recommendation. Safari lodge prices include meals, while the hotel site doesn't say what its prices include, so those totals aren't like for like.</p>
<h3>How the numbers were made</h3><div class="two"><ul>
<li><b>Flights:</b> economy return for one adult. Each is KAYAK's middle price for the month you'd leave, from the last 12 months of searches. The price links to its page.</li>
<li><b>Hotels:</b> the average recent price of two or three named hotels, for one room. I used 4-star chains such as Hilton, Radisson, Novotel and Mercure where they had a price, and the nearest local hotels where they didn't. I then raised or lowered it for the season. That last step is my estimate. The hotels and original prices are listed at the end.</li>
<li><b>Total for two:</b> both return flights plus 11 nights in one room, rounded to the nearest A$100 or £50. £1 = A$1.97 and US$1.28 (European Central Bank rates, 21 December 2026).</li></ul><ul>
<li><b>Marks beside a flight price:</b> none = the right month ({n("month")} prices). † = the right month but outside KAYAK's usual range for the route, so shaky ({n("odd")}). ‡ = a year-round figure because no monthly one exists ({n("year")}). § = two tickets added together because KAYAK has no page for the whole trip ({n("join")}). ¶ = from anywhere in Australia, not just Melbourne ({n("wide")}).</li>
<li><b>"Rough" or "weak" beside a hotel price:</b> be more careful with it. Page {{odd}} explains why.</li></ul></div>"""
    T["stops"] = """<p>All but eight places can be reached in the outbound direction on the fastest route found with no wait over 3 hours. These eight can't. Five have a slower route that works, and three have none within the 26-hour travel limit from Melbourne.</p>
<p>This was checked against timetables for the week of 21 December 2026, assuming the flights run daily. The return journey wasn't checked, and 2027 timetables may differ. The prices in this report aren't for these particular routes.</p>"""
    wat, gr, xi, do, rm = g["waterberg", "P1"], g["granada", "P3"], g["xian", "P3"], g["doha", "P1"], g["winelands", "P1"]; q = lambda x, k: round(x["H"]["list"][k]["usd"])
    vf = g["vicfalls", "P2"], g["vicfalls", "P3"]
    road = lambda x, s: float(x["r"][s + "_transfer_h"]) if x["id"] not in ("mara", "serengeti") else 0
    far = ", ".join(sorted({e(nm(x)) + ("" if min(road(x, "london"), road(x, "melbourne")) >= 2.5 else " (from Melbourne only)") for x in R if max(road(x, "london"), road(x, "melbourne")) >= 2.95}))
    split = sorted({nm(x) for x in R if x["r"]["gw"]["LON"] != x["r"]["gw"]["MEL"]})
    T["odd"] = f"""<h2>Prices that look odd</h2><div class="two"><div><h3>Lower than I'd trust</h3><ul>
<li><b>Xi'an and Doha hotels.</b> The chain hotels show about US${q(xi,2)}–{q(xi,1)} a night in Xi'an and US${q(do,0)}–{q(do,2)} in Doha. These are recent winter prices.</li>
<li><b>Vilanculos hotels.</b> One is US${q(g["vilanculos","P3"],0)} a night and the other US${q(g["vilanculos","P3"],1)}, so the average means little.</li>
<li><b>Abu Dhabi.</b> The total uses city hotels. On Saadiyat Island itself, hotels were US$434–629 a night before any seasonal change, which would at least triple the hotel cost.</li>
<li><b>Kabini and Bandhavgarh.</b> Only one priced hotel was found for each.</li>
<li><b>Rishikesh, Corbett and other road-trip places.</b> The long drive from the airport isn't in the total.</li></ul></div>
<div><h3>Higher than they may need to be</h3><ul>
<li><b>Waterberg.</b> {A(wat["aud"])} at Easter, because the two lodges with 2027 rates are small luxury ones at US${q(wat,1):,}–{q(wat,0):,} a night with meals and some activities.</li>
<li><b>Jebel Akhdar.</b> Both hotels used are luxury resorts (US${q(g["jebelakhdar","P3"],0)} and US${q(g["jebelakhdar","P3"],1)} a night). Nizwa, below the mountain, has 4-star hotels at US${q(g["nizwa","P1"],1)}–{q(g["nizwa","P1"],0)}.</li>
<li><b>Cape Winelands and Victoria Falls.</b> The seasonal change pushed these hotels up by 50–60% (Winelands at Easter, Victoria Falls in April and May), based on patchy monthly figures. Without it, the totals would be {A(rm["aud"] - rm["H"]["usd"] * (1 - 1 / rm["H"]["fac"]) * 11 * 1.5426)} for the Winelands at Easter and {A(vf[0]["aud"] - vf[0]["H"]["usd"] * (1 - 1 / vf[0]["H"]["fac"]) * 11 * 1.5426)} for Victoria Falls in late April.</li>
<li><b>London to Granada in late May.</b> £{near(gr["L"]["amount"],10)} is above KAYAK's usual £{round(gr["L"]["lo"])}–{round(gr["L"]["hi"])} for the route. Flying to Malaga instead may be cheaper, but I didn't price it from London.</li>
<li><b>Mara and Serengeti.</b> The totals include light-aircraft flights at US$471 and about US$690 return each. The Serengeti one is worked out from one-way fares.</li></ul></div></div>"""
    T["trust"] = f"""<div class="three"><div><h2>How far to trust the prices</h2><ul>
<li><b>Fair</b> means the right month and a normal-looking price, or a published 2027 lodge rate. <b>Rough</b> means something is missing or stretched. <b>Weak</b> means it's pieced together or rests on one source.</li>
<li><b>Flights:</b> {sum(x["grade"] == "fair" for x in F)} of {len(F)} are fair, {sum(x["grade"] == "rough" for x in F)} rough and {sum(x["grade"] == "weak" for x in F)} weak. <b>Hotels:</b> {hg("fair")} of {len(R)} are fair, {hg("rough")} rough and {hg("weak")} weak. The spreadsheet gives the rating and reason for every price.</li>
<li>The hotel site doesn't say whether taxes are included, and it shows no star rating for some hotels. For about half the hotels the price is in the page's data, not its visible text, so you may not see it when you click through.</li>
<li>Safari lodge rates are published as "from" prices, so the room you want may cost more. I treated "per unit" rates as one room for two.</li></ul>
</div><div><h2>What's missing</h2><ul>
<li>No price was found for the exact 2027 dates, except the lodges' published rates. Booking.com returned a robot check when asked for dated prices, so I stopped using it.</li>
<li>Airport transfers aren't priced. The spreadsheet gives the distance or time. These need about 3 to 5 hours by road each way: {far}.</li>
<li>The two travellers use different airports in {len(split)} places ({", ".join(e(x) for x in split)}), so they'd have to meet up on the ground.</li></ul></div><div><h2>Choices I made</h2><ul>
<li>Dates: 22 March – 2 April, 18 – 29 April and 19 – 30 May, 11 nights each. Everything assumes both people arrive and leave together.</li>
<li>I kept all 83 places on the current list, plus the 13 that would join it if rain is judged by hours instead of rainy days. Those are tagged "Waiting on the rain rule".</li>
<li>No place was removed because of the stopover rule or its price.</li>
<li>The seasonal hotel change compares all hotels' average price in the travel month with December and January. I limited it to between 20% less and 60% more, because the monthly figures jump around in small towns.</li>
<li>Two tickets bought separately (§) carry a risk: if the first flight is late, the second airline doesn't have to help.</li></ul></div></div>"""
    T["hot"] = """<p>Prices are the average nightly price each site showed on 22 December 2026, in US dollars, before my seasonal change. A star after the seasonal figure means I limited it. Safari lodge prices are the average per night for two people over the 11 nights, from published 2027 rates.</p>"""
    return T
