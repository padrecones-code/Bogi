# Holiday destination screen, 2027: first pass

Research only: no bookings, no prices, no ranking. Prepared 21 December 2026.

**What this is.** 150 candidate places were screened in order against three hard limits, separately for each period:

1. Travel time from London and from Melbourne.
2. UK FCDO and Australian Smartraveller advice.
3. Climate.

Every candidate appears in `screen_results.csv`, with one row per candidate per period (450 rows) and the step where it failed.

**Funnel**

| Step | Result |
|---|---|
| Candidates | 150 |
| Step 1 travel | 57 pass, 29 borderline, 64 fail |
| Step 2 advice (86 assessed) | 82 pass, 4 fail |
| After Step 3, P1 Easter (overall result) | 10 pass, 12 borderline |
| After Step 3, P2 late April (overall result) | 8 pass, 6 borderline |
| After Step 3, P3 late May (overall result) | 2 pass, 9 borderline |

**Read these caveats before using the shortlist**

1. **Smartraveller levels were not read from Smartraveller pages.** smartraveller.gov.au refused every connection from this environment (HTTP 502/403). The levels come from web-search result summaries restricted to smartraveller.gov.au on 21 Dec 2026. The 2026 Middle East conflict moved several levels during 2026; for example, earlier 2026 snapshots showed the UAE, Qatar, Oman and Jordan at Level 3, and the latest evidence shows Level 2. Check every finalist on the site yourself.
2. **Flight times come from schedules published for the week of 21 Dec 2026** (FlightAware), not March–May 2027 schedules, which were not available.
   - Seasonal summer routes are not visible in December data. This mostly affects London–Greek island and London–Turkish resort flights, and any seasonal Gulf–Mediterranean flights that could shorten the Melbourne side.
   - Journeys marked "constructed" combine two published itineraries with a connection of at least 90 minutes, matched on departure times and assuming the flights run daily. They are not single tickets anyone is selling. 41 of the London journeys and 85 of the Melbourne journeys are constructed.
3. **Climate verdicts use ERA5 reanalysis, as instructed. Station normals disagree materially for many coastal places.**
   - ERA5's 0.25° grid cell can be mostly sea. For example, at Los Cabos in late April ERA5 gives 24.2 °C and the station normal is 30.6 °C.
   - ERA5-derived sunshine runs 1–3 h/day higher than measured sunshine almost everywhere.
   - ERA5 also counts far more wet days than many tropical and mountain stations. For example, in late May ERA5 gives 44% wet days for Mauritius and Port Louis records 19%; in late April ERA5 gives 46% for Kathmandu and the station records 22%. Several fails in the humid tropics rest on wet days as well as dew point.
   - The section "Where station data would change the climate verdict" lists every case where the station normals would flip the result, in both directions.
4. **Air quality is modelled (CAMS), not measured, and covers only 2023–2026.** One period result failed on it alone: Salalah P1, where the climate passes. Aswan P3 and Agra (all periods) are also over the limit, but they fail on heat as well. At Salalah and Aswan, dust dominates and the value swings widely from year to year.
5. **The Gulf, Jordan and Egypt sit inside a region the FCDO describes as "deeply unpredictable"** after the conflict that began in early 2026. None of the shortlisted places is under an advise-against, but airspace closures and flight disruption are explicitly warned about. Advice can change before 2027.

**How to read the tables**

- PASS / BORDERLINE / FAIL follow the screen's rules.
- A climate value marked (B) misses its limit by no more than the tolerance: 1 °C, 1 h, or 5 percentage points. Two or more borderline climate values make the period a FAIL.
- Travel is BORDERLINE between 15 and 17 h from London, or between 21 and 23 h from Melbourne. A place's overall result is BORDERLINE if any step is borderline.
