# Holiday destination screen, 2027: scenario with a 22 h London limit

Research only: no bookings, no prices, no ranking. Prepared 21 December 2026.

**What changed from the main screen (`screen_report.md`).** The London travel limit is raised from 16 h to 22 h door to door, the same as Melbourne. Journey time is measured exactly as before: flights + layovers + transfer to the destination. The borderline band moves with it, to 21–23 h from London. Everything else is unchanged: the Melbourne limit, the advice rules, the climate criteria and their sources.

**New data fetched for this scenario.** Eleven candidates failed the main screen only on the London limit, so they had never been assessed at Steps 2 and 3: Luang Prabang, Lombok, Labuan Bajo, Boracay, Bohol, Ishigaki, La Paz, Honolulu, Maui, Kona and Perth. For these, ERA5 climate, CAMS air quality, marine sea temperature and Wikipedia station tables were fetched on 21 Dec 2026, with the same methods as the main screen. Perth's hazard notes (smoke from DBCA prescribed burning; CDC: no malaria) were added from DBCA and CDC pages. Smartraveller does not apply to Perth, because it is domestic for the Melbourne traveller.

**Funnel**

| Step | Main screen (16 h) | This scenario (22 h) |
|---|---|---|
| Step 1 travel | 57 pass, 29 borderline, 64 fail | 78 pass, 19 borderline, 53 fail |
| Step 2 advice | 82 pass, 4 fail | 93 pass, 4 fail |
| After Step 3, P1 Easter | 10 pass, 12 borderline | 13 pass, 12 borderline |
| After Step 3, P2 late April | 8 pass, 6 borderline | 10 pass, 6 borderline |
| After Step 3, P3 late May | 2 pass, 9 borderline | 3 pass, 9 borderline |

**What the higher limit adds**

- **La Paz (Baja California Sur):** PASS in P1 and P2.
- **Maui (Wailea):** BORDERLINE in P1 (high 25.8 °C); PASS in P2 and P3.
- **Perth:** PASS in P1.
- **Puerto Vallarta, P1:** moves from BORDERLINE to PASS, because its 15.6 h London time is no longer borderline.
- **Everywhere else:** for every other candidate, including Bali, Vietnam, Lombok, the Philippines, Ishigaki and Luang Prabang, the extra London hours change nothing. They fail on climate, chiefly on dew point.

**Caveats specific to this scenario**

1. **ERA5 is unreliable for Hawaii.** Honolulu fails on ERA5 because the high is 23.8–24.9 °C. The station figures are 27.7–29.6 °C, under which Honolulu passes in P2 and P3. Kona's ERA5 cell gives 78–93% wet days, against 15–18% at Kona airport; on station figures, Kona passes in all three periods. In both cases the ERA5 cell probably takes in sea or the wetter upslope terrain. Treat the Honolulu and Kona fails as unreliable; see "Where station data would change the climate verdict".
2. **Most of the new London journeys are constructed connections or have long layovers.** Examples: London–Mexico City–La Paz 18.6 h; London–Vancouver–Maui 17.5 h; Lombok 21.2 h via Singapore and Bali.
3. **Two places were not searched again at the higher limit.** London searches were widened through hubs only for candidates within 3 h of the old 16 h limit. El Nido (23.1 h) and Fiji (25.4 h) were not searched again, so faster routes may exist. Both are humid tropical places; their neighbours in this screen fail on dew point, but this was not checked for them.
4. **All the main screen's caveats still apply.** These are: Smartraveller read from search summaries; December 2026 schedules; ERA5 against station disagreements; modelled air quality; and Middle East volatility.

**How to read the tables**

- PASS / BORDERLINE / FAIL follow the screen's rules, with the London travel thresholds above.
- A climate value marked (B) misses its limit by no more than the tolerance: 1 °C, 1 h, or 5 percentage points. Two or more borderline climate values make the period a FAIL.
- The methods section at the end is shared with the main screen. Read its travel thresholds as 22 h (pass ≤ 21 h, borderline 21–23 h) for London in this scenario.
