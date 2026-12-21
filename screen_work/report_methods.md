

## Data sources and access dates

| What | Source | Accessed | Notes |
|---|---|---|---|
| Flight schedules and published one-stop itineraries | FlightAware Flight Finder, `https://www.flightaware.com/live/findflight?origin=…&destination=…`, rendered in headless Chromium | 21 Dec 2026 | Schedules for the days around access (northern winter). 2027 schedules not yet published there. The raw pages (about 700 MB) were not committed; `fa_fetch.js` re-fetches them. |
| Airport coordinates and time zones | `airportsdata` Python package (IATA database) | 21 Dec 2026 | Used to convert local departure and arrival times to UTC. |
| Road transfer times | OSRM routing on OpenStreetMap, `router.project-osrm.org` | 21 Dec 2026 | Free-flow driving time from the airport to the screening point. |
| Non-road transfers (bush flights, seaplanes, ferries, Khasab border road, Praslin) | Operator timetables and pages: Safarilink, Airkenya, Coastal Aviation, Mack Air, Trans Maldivian, Makruzz, Cat Cocos, RSI airport and others | 21 Dec 2026 | URLs per candidate in the CSV `*_source` columns and in `screen_work/transfers.json`. |
| UK advice | GOV.UK content API (`https://www.gov.uk/api/content/foreign-travel-advice/<country>`), "Warnings and insurance" section | 21 Dec 2026 | Each page's last-updated date is in the CSV (`fcdo_page_updated`). |
| Australian advice | smartraveller.gov.au, via web-search result summaries only (site blocked) | 21 Dec 2026 | Confidence per country is in the CSV (`smartraveller_confidence`). |
| Climate (primary) | Open-Meteo Historical Weather API, `archive-api.open-meteo.com`, `models=era5` | 21 Dec 2026 | 2006–2025 (the 20 most recent complete years), hourly and daily. |
| Climate (station check) | Wikipedia weather boxes, which cite national met services (mostly 1991–2020 normals) | 21 Dec 2026 | Article and station name per row in the CSV. |
| Sea temperature | Open-Meteo Marine API, `sea_surface_temperature` | 21 Dec 2026 | Only 2023–2026 have data; earlier years return no values. Nearest sea cell, within 0.3°. |
| Air quality | Open-Meteo Air Quality API (CAMS global), hourly `us_aqi` | 21 Dec 2026 | 2023–2026. |
| Tropical cyclones | IBTrACS v04r01, NOAA NCEI (`ibtracs.{NI,SI,WP,EP,NA,SP}.list.v04r01.csv`) | 21 Dec 2026 | |
| Monsoon/wet season, smoke/haze/dust | National met services where found (IMD, TMD, JMA, HKO, KMD, NWS, Maldives Met and others), otherwise climate summaries | 21 Dec 2026 | The source quality is noted per row. |
| Malaria | CDC Yellow Book 2026, malaria information by country | 21 Dec 2026 | TravelHealthPro refused scripted requests (HTTP 406). |
| Thailand–Cambodia border distance (Koh Chang) | Natural Earth 1:10m admin-0 land boundaries (naciscdn.org) | 21 Dec 2026 | |

## How the values were calculated

### Travel time (Step 1)

- **Journey time.** Journey time = scheduled first departure to scheduled final arrival (UTC), plus the transfer from the arrival airport to the destination. Check-in time and getting to the London or Melbourne airport are not included.
- **London.** LHR and LGW were searched for every candidate. STN and LTN were also searched for Europe, North Africa, Egypt and the Middle East. LCY was not searched.
- **Melbourne.** MEL only.
- **Published itineraries.** FlightAware lists nonstop and one-stop itineraries operated or sold together, with their layovers. The fastest listed itinerary was used.
- **Constructed connections.** Where no listed itinerary existed, or the best was within 3 h of the limit, itineraries were chained through regional hubs. The hubs are listed in `screen_work/make_pairs2.py`; for example, DXB, DOH, AUH, IST, ATH, SIN, KUL, BKK, HKG, JNB, NBO, ADD, LAX, DFW, IAH and MIA. Legs were matched on time of day, assuming daily operation, with a connection of at least 90 minutes. No airport changes were allowed.
- **Transfers.**
  - Road: OSRM free-flow time. This underestimates real time where there is traffic, a border or poor roads.
  - Khasab from Dubai: 180 min, including the Tibat border.
  - Non-road: the operator's published duration plus the stated minimum connection. Masai Mara 270 min, Amboseli 245, Serengeti 220, Okavango 135, Praslin 134 (20 min flight + 24 min road + 90 min connection), North Malé speedboat 30, Baa seaplane 125, Havelock ferry 195, Koh Chang 90, Gili 120, Boracay via Caticlan 60.
  - Fixed-schedule transfers can force an overnight stay. Baa seaplanes need arrival in Malé by about 15:30; Amboseli flights in April–May leave at 07:30 only; the last Havelock ferry is at 14:00. These overnight risks are not added to the totals.
- **Thresholds.** The hard limits are 16 h from London and 22 h from Melbourne. As the brief asks, anything 15–17 h from London or 21–23 h from Melbourne is marked BORDERLINE, not PASS or FAIL. So PASS means ≤ 15 h / ≤ 21 h, and a journey up to 1 h over a hard limit is BORDERLINE rather than FAIL. Anything over 17 h / 23 h is a FAIL.

### Advice (Step 2)

- **FCDO.** The "Warnings and insurance" text for each country was read against the destination area and its airport transfer route.
- **Smartraveller.** Levels were taken per country, plus any regional Level 3 or 4 zone covering the area.
- **Fail rule.** A candidate fails on FCDO "all travel" or "all but essential travel", or on Smartraveller Level 3 or 4.

### Climate (Step 3)

- **Data.** For each candidate, one request per year (21 Mar – 31 May, 2006–2025) to the ERA5 model, in local time. Only the exact calendar days of each period were kept; each period has 280–300 days of data.
- **Daily maximum.** The maximum of the hourly 2 m temperatures in the local day; this was within 0.4 °C of Open-Meteo's own daily maximum (mean difference 0.03 °C; checked on 720 days at five locations).
- **Dew point.** The dew point at the hour of that maximum. This value is used for the dew-point criterion and for the heat index. The daily-mean dew point is also given in the CSV.
- **Heat index.** Calculated for each day with the US NWS method: the simple formula first, then the Rothfusz regression if the average of the simple result and the temperature is ≥ 80 °F, then the low-RH and high-RH adjustments. RH comes from the temperature and dew point using the Magnus formula (Alduchov–Eskridge coefficients). The daily heat indices were then averaged.
- **Wet day.** A day with ERA5 daily precipitation ≥ 1.0 mm.
- **Other values.**
  - Sunshine: Open-Meteo `sunshine_duration`, which ERA5 estimates from direct radiation.
  - Wind: daily mean 10 m wind speed.
  - Overnight low: daily minimum temperature.
- **Air quality rule.** A period fails if the mean hourly CAMS US AQI over that period's days in 2023–2026 is above 150. Using the median of the yearly means instead gives the same result for Salalah P1 (yearly means 57, 303, 236 and 160) and Aswan P3 (66, 120, 232 and 209). Aswan P3 fails on heat anyway.
- **Station check.**
  - Monthly normals were turned into daily values. Each month's normal sits at the middle of the month, and the days between are interpolated linearly between neighbouring months (February to June were read). The daily values were then averaged over the period's own calendar days. Late May therefore leans towards June, and Easter towards a mix of late March and early April.
  - This interpolation does not exactly preserve each month's average, but the error is small next to the other differences between station and ERA5.
  - Sunshine per day = monthly hours ÷ days in the month.
  - Rain days % = days ÷ days in the month. The rain-day threshold differs between stations (≥ 0.1, 0.2, 0.25, 0.5 or 1 mm, or ≥ 0.01 in; some tables do not state one) and is recorded per row.
  - A disagreement counts as material if the high differs by ≥ 1.5 °C, sunshine by ≥ 1.5 h, or rain days by ≥ 10 percentage points.
  - Verdicts stay on ERA5. Station values are reported alongside, and the flips are listed above.
- **Cyclones.** Tropical storms (≥ 34 kt in USA or WMO wind) whose centre passed within 300 km of the screening point on the period's calendar dates, 1981–2025 (45 seasons). The count and the storm names are in the CSV.
- **Screening point.** Each candidate's coordinates are a point chosen in the destination area. The ERA5 grid cell actually used is recorded in `era5_grid`.

## Assumptions

- **Schedules.** December 2026 schedules are assumed to represent March–May 2027.
  - Northern-summer seasonal flights will mainly help the London side, which is not the binding limit for any Mediterranean candidate.
  - Long-haul frequencies can change. In particular, Air Mauritius Perth–Mauritius, SriLankan Colombo–Seychelles and the Qantas Perth–Johannesburg link underpin the Melbourne times for Mauritius, Mahé, Kruger, Cape Town and Durban.
- **Fastest journey.** "Fastest realistic journey" is taken as the fastest itinerary found, whatever its price or day of week.
- **Constructed connections.** Constructed connections assume daily operation and that the airlines will sell or protect the connection. Neither is verified.
- **Coordinates.** The coordinates are author-chosen screening points, for example Dubai Marina for Dubai and Saadiyat for Abu Dhabi. A different point in the same area can land in a different ERA5 cell.
- **Advice.** Advice is as of 21 Dec 2026 and can change before travel.

## Data gaps

- **Smartraveller.** No advice page was found for Cape Verde, Réunion, Barbados, Antigua and Barbuda, St Lucia, Aruba or Turks and Caicos. All of them failed Step 1, so this changes nothing. Rwanda's Volcanoes NP may fall inside a Level 3 border zone; this is unresolved, but Rwanda failed Step 1.
- **Flights.** No itinerary was found to South Luangwa (Mfuwe) or Bagan (Nyaung-U) through the hubs searched. Both are recorded as Step 1 FAIL (no data), and Bagan would also fail Step 2.
- **Station tables.** No usable Wikipedia station table was found for Nha Trang or Koh Chang; both fail Step 3 on ERA5 by wide margins. Many station tables lack sunshine hours, so that comparison shows "no data". Mauritius is compared against Port Louis, which is north-west, so the Belle Mare comparison is indirect.
- **Sea temperature.** Sea temperature has only 4 years of data (2023–2026) and comes from the nearest sea cell. It is a rough guide.
- **Hazard sources.** Several monsoon and haze flags rest on secondary sources such as Wikipedia, World Bank climate pages or travel climate sites; the `monsoon_source` and `haze_source` columns say which. Some onset dates come from a single year's outlook rather than a long-term normal: Bali/Nusa Tenggara, Rwanda, Guanacaste and Sri Lanka 2026.
- **Air quality.** The air-quality model (CAMS) is known to carry large dust signals. Measured AQI for the finalists was not checked.

## Files

- `screen_results.csv`: one row per candidate per period, with every value, status and source.
- `screen_work/`: the scripts and processed data. The large raw downloads (FlightAware pages, IBTrACS, ERA5, CAMS and marine yearly files, Wikipedia pages) are not committed; the scripts re-fetch them.
  - `candidates.py`: the candidate list.
  - `fa_fetch.js`, `fa_parse.py`, `travel*.py`: travel time.
  - `advice.py`, `smartraveller.json`, `fcdo/`: travel advice.
  - `climate.py`, `env.py`, `cyclones.py`, `hazards.json`, `wiki_*.py`: climate and hazards.
  - `assemble.py`, `report.py`: the outputs.
