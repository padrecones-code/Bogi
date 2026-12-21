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


## P1 Easter (21 Mar – 4 Apr 2027): destinations that pass or are borderline

Listed by region, not ranked. (B) = borderline on that value. Travel times are door to door: flights + layovers + transfer to the destination.

| Destination | Result | High °C | Dew pt °C | Heat index °C | Sun h/day | Wet days % | Sea °C | Wind km/h | London h | Melbourne h | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dubai (Marina/JBR beach) (United Arab Emirates) | PASS | 31.5 | 11.0 | 30.4 | 10.8 | 7.3 | 24.4 | 14.5 | 7.3 | 14.6 | haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 102, 13% of days peak >150 |
| Abu Dhabi (Saadiyat Island) (United Arab Emirates) | PASS | 29.4 | 12.8 | 28.8 | 10.9 | 5.3 | 24.4 | 16.2 | 7.4 | 14.6 | station vs ERA5: high 31.8 vs ERA5 29.4; sun 9.1 h vs ERA5 10.9 h; haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 91, 7% of days peak >150 |
| Ras Al Khaimah (Al Marjan beaches) (United Arab Emirates) | PASS | 29.5 | 13.4 | 29.1 | 10.8 | 6.7 | 24.4 | 13.6 | 7.8 | 15.0 | station vs ERA5: high 32.5 vs ERA5 29.5; sun 8.6 h vs ERA5 10.8 h; haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 98, 10% of days peak >150 |
| Fujairah east coast (Al Aqah) (United Arab Emirates) | PASS | 28.1 | 14.8 | 28.1 | 10.8 | 7.7 | 24.7 | 10.2 | 8.5 | 15.8 | station vs ERA5: high 30.7 vs ERA5 28.1; haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 83, 10% of days peak >150 |
| Doha (Qatar) | PASS | 28.6 | 10.7 | 27.8 | 11.0 | 7.7 | 23.3 | 18.2 | 6.8 | 14.5 | station vs ERA5: sun 8.4 h vs ERA5 11.0 h; sea below 24°C; haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 103, 28% of days peak >150 |
| Muscat coast (Oman) | BORDERLINE | 32.5 (B) | 12.7 | 31.8 | 11.2 | 6.0 | 25.8 | 9.6 | 6.5 | 16.3 | climate borderline: high; station vs ERA5: sun 9.3 h vs ERA5 11.2 h; season: Tail of light winter-rain period (Dec–Apr); not a monsoon; haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 88, 17% of days peak >150; malaria: LOW: CDC Oman: 'Rare sporadic transmission after importation only'; prophylaxis 'None (insect bite precautions and mosquito avoidance only)' |
| Musandam (Khasab) (Oman) | PASS | 31.1 | 12.1 | 30.3 | 10.8 | 9.7 | 24.1 | 5.6 | 9.8 | 17.0 | haze/dust: Spring dust storms (Feb–Mar season tail); AQI: mean 82, 15% of days peak >150; malaria: LOW: CDC Oman: 'Rare sporadic transmission after importation only'; prophylaxis 'None (insect bite precautions and mosquito avoidance only)' |
| Aqaba (Red Sea coast) (Jordan) | BORDERLINE | 27.7 | 4.4 | 26.3 | 11.4 | 2.7 | 21.6 | 9.1 | 8.8 | 21.9 (B) | Melbourne travel borderline; sea below 24°C; haze/dust: Spring khamsin/dust storms possible |
| Dead Sea (Jordan, Sweimeh resorts) | BORDERLINE | 25.3 (B) | 11.7 | 24.8 | 11.1 | 12.7 | n/a (inland) | n/a (inland) | 5.9 | 19.0 | climate borderline: high; station vs ERA5: high 26.8 vs ERA5 25.3; haze/dust: Spring khamsin/dust storms possible |
| Hurghada / El Gouna (Egypt) | BORDERLINE | 25.3 (B) | 9.2 | 24.7 | 11.6 | 0.3 | 22.2 | 18.7 | 5.5 | 21.2 (B) | climate borderline: high; Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 9.1 h vs ERA5 11.6 h; sea below 24°C; haze/dust: Khamsin dust-storm season (Mar–May); AQI: mean 69, 3% of days peak >150 |
| Luxor (Egypt) | BORDERLINE | 30.7 | 3.3 | 28.9 | 11.6 | 0.0 | n/a (inland) | n/a (inland) | 5.4 | 21.4 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 10.0 h vs ERA5 11.6 h; haze/dust: Khamsin dust-storm season (Mar–May); AQI: mean 128, 38% of days peak >150 |
| Aswan (Egypt) | BORDERLINE | 32.2 (B) | 2.5 | 30.2 | 11.6 | 0.0 | n/a (inland) | n/a (inland) | 8.4 | 22.0 (B) | climate borderline: high; London routing is a constructed connection; Melbourne travel borderline; Melbourne routing is a constructed connection; haze/dust: Khamsin dust-storm season (Mar–May); AQI: mean 150, 47% of days peak >150 |
| Cairo / Giza (Egypt) | PASS | 26.2 | 5.4 | 25.1 | 11.3 | 1.3 | n/a (inland) | n/a (inland) | 5.5 | 20.4 | Melbourne routing is a constructed connection; station vs ERA5: sun 9.1 h vs ERA5 11.3 h; low 13.3°C overnight; haze/dust: Khamsin dust-storm season (Mar–May); AQI: mean 84, 5% of days peak >150 |
| Kruger (Sabi Sand) (South Africa) | BORDERLINE | 30.2 | 16.4 | 30.4 | 9.5 | 25.3 (B) | n/a (inland) | n/a (inland) | 15.7 | 22.1 (B) | climate borderline: wet days; Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: high 32.1 vs ERA5 30.2; wet days 2% vs ERA5 25%; season: End of summer rainy season (SANParks: rains Oct–Mar/Apr); malaria: HIGH: CDC South Africa lists 'Mpumalanga Province: Ehlanzeni District' and 'Kruger National Park' (Sabi Sand lies in Ehlanzeni, adjoining Kruger); chemoprophylaxis recommended |
| La Paz (Baja California Sur) (Mexico) | PASS | 29.3 | 7.2 | 27.9 | 11.6 | 0.0 | 22.1 | 8.3 | 18.6 | 20.1 | London routing is a constructed connection; Melbourne routing is a constructed connection; station vs ERA5: sun 9.2 h vs ERA5 11.6 h; sea below 24°C |
| Puerto Vallarta (Mexico) | PASS | 31.1 | 17.0 | 31.7 | 11.6 | 0.7 | 24.7 | 5.3 | 15.6 | 20.8 | London routing is a constructed connection; Melbourne routing is a constructed connection; station vs ERA5: high 27.4 vs ERA5 31.1 |
| Ixtapa / Zihuatanejo (Mexico) | BORDERLINE | 31.4 | 19.1 | 33.0 | 11.6 | 0.0 | 27.1 | 5.6 | 15.8 | 21.0 (B) | London routing is a constructed connection; Melbourne travel borderline; Melbourne routing is a constructed connection |
| Cancún (Mexico) | BORDERLINE | 28.2 | 20.6 (B) | 30.5 | 11.4 | 15.0 | 26.9 | 17.1 | 11.5 | 20.9 | climate borderline: dew point; Melbourne routing is a constructed connection; station vs ERA5: high 31.2 vs ERA5 28.2; sun 8.4 h vs ERA5 11.4 h; haze/dust: Occasional smoke from Yucatán Peninsula fires in burning season (Mar–May) |
| Phoenix / Scottsdale (USA) | PASS | 26.9 | -4.1 | 25.2 | 11.4 | 5.0 | n/a (inland) | n/a (inland) | 11.3 | 17.0 | low 12.4°C overnight |
| Palm Springs (USA) | BORDERLINE | 25.9 (B) | 1.2 | 24.5 | 11.5 | 8.3 | n/a (inland) | n/a (inland) | 13.2 | 18.2 | climate borderline: high; station vs ERA5: high 28.3 vs ERA5 25.9; low 12.7°C overnight |
| Miami Beach (USA) | BORDERLINE | 25.6 (B) | 16.9 | 26.2 | 11.2 | 22.0 | 25.1 | 15.8 | 10.4 | 21.1 (B) | climate borderline: high; Melbourne travel borderline; Melbourne routing is a constructed connection |
| Florida Gulf coast (Naples) (USA) | PASS | 26.0 | 16.0 | 26.5 | 11.2 | 15.7 | 23.9 | 13.6 | 12.4 | 21.0 | Melbourne routing is a constructed connection; sea below 24°C |
| Orlando (USA) | PASS | 26.9 | 12.3 | 26.6 | 10.4 | 21.0 | n/a (inland) | n/a (inland) | 10.1 | 20.5 | Melbourne routing is a constructed connection |
| Hawaii – Maui (Wailea) (USA) | BORDERLINE | 25.8 (B) | 16.3 | 26.0 | 11.1 | 21.7 | 25.0 | 9.8 | 17.5 | 14.5 | climate borderline: high; Melbourne routing is a constructed connection; station vs ERA5: high 28.7 vs ERA5 25.8; sun 7.8 h vs ERA5 11.1 h; season: Late in winter wet season (Oct–Apr) |
| Perth (Australia) | PASS | 26.3 | 12.3 | 25.9 | 10.5 | 10.0 | 22.9 | 18.2 | 17.1 | 4.3 | station vs ERA5: high 28.2 vs ERA5 26.3; sea below 24°C; cyclones: 1 storm(s) within 300 km in these weeks 1981–2025 (NED 1989 (45 kt)); haze/dust: Autumn prescribed-burning season: DBCA burns can bring smoke over the metro area |

25 destinations pass or are borderline in P1.


## P2 Late April (17 – 30 Apr 2027): destinations that pass or are borderline

Listed by region, not ranked. (B) = borderline on that value. Travel times are door to door: flights + layovers + transfer to the destination.

| Destination | Result | High °C | Dew pt °C | Heat index °C | Sun h/day | Wet days % | Sea °C | Wind km/h | London h | Melbourne h | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fujairah east coast (Al Aqah) (United Arab Emirates) | PASS | 31.9 | 15.6 | 32.0 | 12.0 | 1.4 | 26.8 | 9.7 | 8.5 | 15.8 | station vs ERA5: high 35.1 vs ERA5 31.9; AQI: mean 92, 23% of days peak >150 |
| Aqaba (Red Sea coast) (Jordan) | BORDERLINE | 32.5 (B) | 5.7 | 30.6 | 12.3 | 0.4 | 22.7 | 9.4 | 8.8 | 21.9 (B) | climate borderline: high; Melbourne travel borderline; sea below 24°C; haze/dust: Spring dust-storm peak (April) |
| Dead Sea (Jordan, Sweimeh resorts) | PASS | 30.2 | 12.8 | 29.6 | 12.2 | 5.4 | n/a (inland) | n/a (inland) | 5.9 | 19.0 | haze/dust: Spring dust-storm peak (April) |
| Hurghada / El Gouna (Egypt) | BORDERLINE | 28.5 | 11.8 | 27.9 | 12.2 | 0.0 | 23.6 | 18.0 | 5.5 | 21.2 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 9.7 h vs ERA5 12.2 h; sea below 24°C; haze/dust: Khamsin season (April typical peak) |
| Cairo / Giza (Egypt) | PASS | 30.4 | 7.2 | 28.9 | 12.0 | 0.4 | n/a (inland) | n/a (inland) | 5.5 | 20.4 | Melbourne routing is a constructed connection; station vs ERA5: sun 9.9 h vs ERA5 12.0 h; haze/dust: Khamsin season (April typical peak) |
| Kruger (Sabi Sand) (South Africa) | BORDERLINE | 28.3 | 13.9 | 27.9 | 9.4 | 13.6 | n/a (inland) | n/a (inland) | 15.7 | 22.1 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: high 30.2 vs ERA5 28.3; wet days 1% vs ERA5 14%; malaria: HIGH: CDC South Africa lists 'Mpumalanga Province: Ehlanzeni District' and 'Kruger National Park' (Sabi Sand lies in Ehlanzeni, adjoining Kruger); chemoprophylaxis recommended |
| La Paz (Baja California Sur) (Mexico) | PASS | 31.5 | 7.9 | 29.9 | 12.1 | 0.0 | 23.4 | 8.4 | 18.6 | 20.1 | London routing is a constructed connection; Melbourne routing is a constructed connection; station vs ERA5: sun 9.9 h vs ERA5 12.1 h; sea below 24°C |
| Puerto Vallarta (Mexico) | BORDERLINE | 32.2 (B) | 18.2 | 33.4 | 12.0 | 0.0 | 25.7 | 5.5 | 15.6 | 20.8 | climate borderline: high; London routing is a constructed connection; Melbourne routing is a constructed connection; station vs ERA5: high 28.2 vs ERA5 32.2 |
| Ixtapa / Zihuatanejo (Mexico) | BORDERLINE | 31.8 | 19.7 | 33.8 | 12.0 | 0.0 | 28.0 | 5.6 | 15.8 | 21.0 (B) | London routing is a constructed connection; Melbourne travel borderline; Melbourne routing is a constructed connection |
| Phoenix / Scottsdale (USA) | PASS | 31.3 | -4.0 | 28.9 | 12.4 | 2.5 | n/a (inland) | n/a (inland) | 11.3 | 17.0 |  |
| Palm Springs (USA) | PASS | 29.9 | 2.2 | 28.0 | 12.5 | 4.3 | n/a (inland) | n/a (inland) | 13.2 | 18.2 | station vs ERA5: high 31.6 vs ERA5 29.9; AQI: mean 71, 16% of days peak >150 |
| Las Vegas (USA) | PASS | 27.9 | -4.3 | 26.0 | 12.5 | 4.6 | n/a (inland) | n/a (inland) | 11.5 | 18.2 |  |
| Miami Beach (USA) | BORDERLINE | 26.9 | 18.3 | 27.9 | 11.8 | 27.9 (B) | 26.3 | 15.3 | 10.4 | 21.1 (B) | climate borderline: wet days; Melbourne travel borderline; Melbourne routing is a constructed connection |
| Florida Gulf coast (Naples) (USA) | PASS | 27.9 | 17.4 | 28.8 | 11.7 | 22.9 | 25.9 | 13.2 | 12.4 | 21.0 | Melbourne routing is a constructed connection |
| Orlando (USA) | PASS | 28.6 | 14.4 | 28.6 | 11.3 | 18.9 | n/a (inland) | n/a (inland) | 10.1 | 20.5 | Melbourne routing is a constructed connection |
| Hawaii – Maui (Wailea) (USA) | PASS | 26.4 | 16.6 | 26.7 | 11.7 | 15.4 | 25.6 | 9.6 | 17.5 | 14.5 | Melbourne routing is a constructed connection; station vs ERA5: high 29.5 vs ERA5 26.4; sun 8.1 h vs ERA5 11.7 h; wet days 26% vs ERA5 15%; season: End of wet season |

16 destinations pass or are borderline in P2.


## P3 Late May (18 – 31 May 2027): destinations that pass or are borderline

Listed by region, not ranked. (B) = borderline on that value. Travel times are door to door: flights + layovers + transfer to the destination.

| Destination | Result | High °C | Dew pt °C | Heat index °C | Sun h/day | Wet days % | Sea °C | Wind km/h | London h | Melbourne h | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Petra / Wadi Musa (Jordan) | PASS | 28.4 | 4.1 | 27.0 | 12.9 | 2.9 | n/a (inland) | n/a (inland) | 7.8 | 20.9 | station vs ERA5: high 26.1 vs ERA5 28.4; haze/dust: Khamsin dust episodes still possible (JMD warnings in May 2026) |
| Hurghada / El Gouna (Egypt) | BORDERLINE | 31.6 | 14.0 | 31.1 | 12.8 | 0.4 | 25.1 | 20.0 | 5.5 | 21.2 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 10.6 h vs ERA5 12.8 h; wind ≥20 km/h; haze/dust: Khamsin season (Mar–Jun) |
| Ayia Napa / Protaras (Cyprus) | BORDERLINE | 27.0 | 15.3 | 27.1 | 13.3 | 4.6 | 22.0 | 9.0 | 5.4 | 21.0 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 11.4 h vs ERA5 13.3 h; sea below 24°C; haze/dust: Saharan dust episodes (spring peak) |
| Athens Riviera (Greece) | BORDERLINE | 28.1 | 11.0 | 27.4 | 12.8 | 18.6 | 20.0 | 8.6 | 3.5 | 21.1 (B) | Melbourne travel borderline; station vs ERA5: high 25.7 vs ERA5 28.1; sun 9.9 h vs ERA5 12.8 h; sea below 24°C; haze/dust: Saharan dust episodes (spring peak) |
| Antalya (Turkey) | BORDERLINE | 29.3 | 13.1 | 28.7 | 13.1 | 15.7 | 22.8 | 6.9 | 4.5 | 22.9 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: sun 9.8 h vs ERA5 13.1 h; sea below 24°C; haze/dust: Saharan dust episodes (spring peak) |
| Kruger (Sabi Sand) (South Africa) | BORDERLINE | 27.2 | 9.3 | 26.3 | 9.5 | 3.6 | n/a (inland) | n/a (inland) | 15.7 | 22.1 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; low 14.0°C overnight; AQI: mean 48, 2% of days peak >150; malaria: HIGH: CDC South Africa lists 'Mpumalanga Province: Ehlanzeni District' and 'Kruger National Park' (Sabi Sand lies in Ehlanzeni, adjoining Kruger); chemoprophylaxis recommended |
| Durban / Umhlanga (South Africa) | BORDERLINE | 25.3 (B) | 15.2 | 25.2 | 9.2 | 15.0 | 23.2 | 11.1 | 13.4 | 19.4 | climate borderline: high; Melbourne routing is a constructed connection; station vs ERA5: sun 7.3 h vs ERA5 9.2 h; sea below 24°C; AQI: mean 74, 2% of days peak >150 |
| Los Cabos (Mexico) | BORDERLINE | 25.1 (B) | 14.4 | 25.1 | 12.5 | 1.1 | 24.0 | 17.1 | 15.5 | 18.4 | climate borderline: high; Melbourne routing is a constructed connection; station vs ERA5: high 33.1 vs ERA5 25.1; sea below 24°C |
| Palm Springs (USA) | BORDERLINE | 32.7 (B) | 5.8 | 30.8 | 13.3 | 3.9 | n/a (inland) | n/a (inland) | 13.2 | 18.2 | climate borderline: high; station vs ERA5: high 36.2 vs ERA5 32.7; AQI: mean 72, 7% of days peak >150 |
| Las Vegas (USA) | PASS | 31.7 | -1.4 | 29.3 | 13.4 | 3.2 | n/a (inland) | n/a (inland) | 11.5 | 18.2 |  |
| Moab (Arches/Canyonlands) (USA) | BORDERLINE | 28.3 | -3.1 | 26.4 | 13.3 | 10.0 | n/a (inland) | n/a (inland) | 14.6 | 21.8 (B) | Melbourne travel borderline; Melbourne routing is a constructed connection; station vs ERA5: high 29.9 vs ERA5 28.3; low 14.1°C overnight |
| Hawaii – Maui (Wailea) (USA) | PASS | 27.4 | 16.9 | 28.0 | 12.4 | 12.9 | 26.2 | 8.6 | 17.5 | 14.5 | Melbourne routing is a constructed connection; station vs ERA5: high 30.6 vs ERA5 27.4; sun 9.1 h vs ERA5 12.4 h |

12 destinations pass or are borderline in P3.


## Candidates that failed

Every candidate that fails in at least one period. For Steps 1 and 2 the failure applies to all three periods. For Step 3 the failing values are given per period; F = fail, B = borderline (two or more borderlines = fail).

| Candidate | Failed at | Why | Passes/borderline in |
|---|---|---|---|
| Dubai (Marina/JBR beach) (United Arab Emirates) | Step 3 climate | P2: high 35.7 F, HI 34.4 B; P3: high 40.3 F, HI 40.8 F | P1 |
| Abu Dhabi (Saadiyat Island) (United Arab Emirates) | Step 3 climate | P2: high 33.3 F; P3: high 37.4 F, HI 39.2 F | P1 |
| Ras Al Khaimah (Al Marjan beaches) (United Arab Emirates) | Step 3 climate | P2: high 33.5 F; P3: high 38.1 F, HI 39.6 F | P1 |
| Fujairah east coast (Al Aqah) (United Arab Emirates) | Step 3 climate | P3: high 36.1 F, HI 38.4 F | P1, P2 |
| Doha (Qatar) | Step 3 climate | P2: high 33.2 F; P3: high 38.5 F, HI 38.8 F | P1 |
| Muscat coast (Oman) | Step 3 climate | P2: high 36.1 F, HI 35.8 F; P3: high 40.4 F, HI 41.4 F | P1 |
| Salalah (Oman) | Step 3 climate | P1: typical US AQI > 150; P2: high 33.1 F, dew 20.0 B, HI 36.0 F; P3: high 34.0 F, dew 24.1 F, HI 41.2 F | – |
| Musandam (Khasab) (Oman) | Step 3 climate | P2: high 35.5 F, HI 34.6 B; P3: high 40.4 F, HI 41.0 F | P1 |
| Nizwa / Jebel Akhdar foothills (Oman) | Step 3 climate | P1: high 33.5 F; P2: high 36.7 F, HI 34.5 B; P3: high 41.0 F, HI 39.1 F | – |
| AlUla (Saudi Arabia) | Step 2 advice | FCDO advises against all but essential travel; Smartraveller Level 4 | – |
| Red Sea Global resorts (Ummahat islands) (Saudi Arabia) | Step 2 advice | FCDO advises against all but essential travel; Smartraveller Level 4 | – |
| Aqaba (Red Sea coast) (Jordan) | Step 3 climate | P3: high 35.9 F, HI 34.2 B | P1, P2 |
| Petra / Wadi Musa (Jordan) | Step 3 climate | P1: high 19.8 F; P2: high 24.8 F | P3 |
| Dead Sea (Jordan, Sweimeh resorts) | Step 3 climate | P3: high 34.0 F, HI 34.5 B | P1, P2 |
| Eilat (Israel) | Step 1 travel | Melbourne 24.2 h | – |
| Tel Aviv (Israel) | Step 2 advice | Smartraveller Level 3 | – |
| Beirut (Lebanon) | Step 2 advice | FCDO advises against all but essential travel; Smartraveller Level 4 | – |
| Sharm el-Sheikh (Egypt) | Step 1 travel | Melbourne 23.7 h | – |
| Dahab (Egypt) | Step 1 travel | Melbourne 24.7 h | – |
| Marsa Alam (Egypt) | Step 1 travel | Melbourne 30.2 h | – |
| Luxor (Egypt) | Step 3 climate | P2: high 35.9 F; P3: high 39.1 F, HI 36.9 F | P1 |
| Aswan (Egypt) | Step 3 climate | P2: high 37.4 F, HI 34.8 B; P3: high 40.4 F, HI 37.8 F, typical US AQI > 150 | P1 |
| Cairo / Giza (Egypt) | Step 3 climate | P3: high 34.0 F | P1, P2 |
| Paphos (Cyprus) | Step 3 climate | P1: high 17.2 F; P2: high 19.8 F; P3: high 23.2 F | – |
| Ayia Napa / Protaras (Cyprus) | Step 3 climate | P1: high 19.9 F; P2: high 23.2 F | P3 |
| Rhodes (Lindos/Faliraki) (Greece) | Step 1 travel | Melbourne 24.2 h | – |
| Crete – Heraklion coast (Greece) | Step 1 travel | Melbourne 23.6 h | – |
| Crete – Chania (Greece) | Step 1 travel | Melbourne 23.8 h | – |
| Kos (Greece) | Step 1 travel | Melbourne 25.1 h | – |
| Santorini (Greece) | Step 1 travel | Melbourne 24.6 h | – |
| Mykonos (Greece) | Step 1 travel | Melbourne 24.9 h | – |
| Corfu (Greece) | Step 1 travel | Melbourne 23.6 h | – |
| Athens Riviera (Greece) | Step 3 climate | P1: high 19.6 F; P2: high 23.1 F | P3 |
| Antalya (Turkey) | Step 3 climate | P1: high 20.9 F, wet 28.3 B; P2: high 24.9 F | P3 |
| Kaş / Kalkan (Turkey) | Step 1 travel | Melbourne 27.3 h | – |
| Fethiye / Ölüdeniz (Turkey) | Step 1 travel | Melbourne 26.1 h | – |
| Bodrum (Turkey) | Step 1 travel | Melbourne 25.2 h | – |
| Cappadocia (Göreme) (Turkey) | Step 1 travel | Melbourne 24.8 h | – |
| Malta | Step 1 travel | Melbourne 24.3 h | – |
| Marrakech (Morocco) | Step 1 travel | Melbourne 27.4 h | – |
| Agadir (Morocco) | Step 1 travel | Melbourne 28.1 h | – |
| Djerba (Tunisia) | Step 1 travel | Melbourne 31.3 h | – |
| Tenerife south (Costa Adeje) (Spain (Canary Islands)) | Step 1 travel | Melbourne 29.8 h | – |
| Gran Canaria (Maspalomas) (Spain (Canary Islands)) | Step 1 travel | Melbourne 28.1 h | – |
| Lanzarote (Spain (Canary Islands)) | Step 1 travel | Melbourne 28.6 h | – |
| Madeira (Funchal) (Portugal) | Step 1 travel | Melbourne 29.2 h | – |
| Sal (Santa Maria) (Cape Verde) | Step 1 travel | Melbourne 34.0 h | – |
| Zanzibar (Nungwi) (Tanzania) | Step 1 travel | Melbourne 23.6 h | – |
| Diani Beach (Kenya) | Step 1 travel | Melbourne 23.2 h | – |
| Masai Mara (Kenya) | Step 1 travel | Melbourne 25.8 h | – |
| Amboseli (Kenya) | Step 1 travel | Melbourne 25.4 h | – |
| Serengeti (Seronera) (Tanzania) | Step 1 travel | Melbourne 25.9 h | – |
| Tarangire / Ngorongoro (Tanzania) | Step 1 travel | Melbourne 25.7 h | – |
| Volcanoes NP (Musanze) (Rwanda) | Step 1 travel | Melbourne 24.3 h | – |
| Cape Town (South Africa) | Step 3 climate | P1: high 24.5 F; P2: high 22.3 F; P3: high 19.3 F, wet 28.9 B | – |
| Durban / Umhlanga (South Africa) | Step 3 climate | P1: dew 21.0 B, wet 35.3 F; P2: high 25.9 B, wet 27.5 B | P3 |
| Okavango Delta (Botswana) | Step 1 travel | Melbourne 27.2 h | – |
| Chobe (Kasane) (Botswana) | Step 1 travel | Melbourne 25.1 h | – |
| Victoria Falls (Zimbabwe / Zambia) | Step 1 travel | Melbourne 23.4 h | – |
| South Luangwa (Zambia) | Step 1 travel | London: no itinerary found in FlightAware schedules; Melbourne: no itinerary found in FlightAware schedules | – |
| Etosha (Namibia) | Step 1 travel | Melbourne 27.2 h | – |
| Sossusvlei (Namibia) | Step 1 travel | Melbourne 26.9 h | – |
| Bazaruto / Vilanculos (Mozambique) | Step 1 travel | Melbourne 24.2 h | – |
| Nosy Be (Madagascar) | Step 1 travel | Melbourne 25.3 h | – |
| Mauritius north-west (Grand Baie / Flic en Flac) | Step 3 climate | P1: dew 23.0 F, wet 68.7 F; P2: dew 22.2 F, wet 67.1 F; P3: high 25.1 B, wet 44.3 F | – |
| Mauritius east (Belle Mare) | Step 3 climate | P1: dew 23.2 F, wet 68.7 F; P2: dew 22.4 F, wet 67.1 F; P3: high 25.3 B, wet 44.3 F | – |
| Réunion west coast (St-Gilles) (France (Réunion)) | Step 1 travel | Melbourne 25.4 h | – |
| Seychelles – Mahé | Step 3 climate | P1: dew 23.3 F, wet 47.3 F; P2: dew 23.6 F, wet 63.6 F; P3: dew 23.4 F, wet 58.9 F | – |
| Seychelles – Praslin | Step 1 travel | Melbourne 23.3 h | – |
| Maldives – North Malé atoll (speedboat resort) | Step 3 climate | P1: dew 23.1 F; P2: dew 24.0 F, wet 52.5 F; P3: dew 24.5 F, wet 74.6 F | – |
| Maldives – Baa atoll (seaplane resort) | Step 3 climate | P1: dew 23.1 F; P2: dew 24.0 F, wet 52.5 F; P3: dew 24.5 F, wet 78.6 F | – |
| Maldives – Addu atoll (Gan) | Step 3 climate | P1: dew 23.4 F, wet 48.0 F; P2: dew 23.8 F, wet 62.5 F; P3: dew 23.7 F, wet 51.4 F | – |
| Sri Lanka south-west coast (Bentota–Galle) | Step 3 climate | P1: dew 24.6 F, HI 37.8 F, wet 75.0 F; P2: dew 26.2 F, HI 39.2 F, wet 92.9 F; P3: dew 26.3 F, HI 37.2 F, wet 98.2 F | – |
| Sri Lanka east coast (Trincomalee/Nilaveli) | Step 3 climate | P1: dew 23.5 F, HI 35.1 F; P2: dew 24.2 F, HI 38.0 F, wet 32.9 F; P3: high 33.2 F, dew 23.8 F, HI 39.3 F | – |
| Sri Lanka east coast (Arugam Bay) | Step 3 climate | P1: dew 23.3 F, HI 36.3 F, wet 45.3 F; P2: high 32.3 B, dew 24.3 F, HI 38.5 F, wet 54.3 F; P3: high 33.6 F, dew 23.9 F, HI 39.9 F, wet 33.2 F | – |
| Sri Lanka Cultural Triangle (Sigiriya) | Step 3 climate | P1: high 33.1 F, dew 20.8 B, HI 36.2 F, wet 31.3 F; P2: high 33.5 F, dew 22.6 F, HI 38.2 F, wet 45.0 F; P3: high 32.4 B, dew 22.7 F, HI 37.0 F | – |
| Goa (north) (India) | Step 3 climate | P1: high 32.0 B, dew 23.0 F, HI 37.1 F; P2: high 32.9 B, dew 24.3 F, HI 39.6 F; P3: high 32.4 B, dew 24.9 F, HI 39.5 F, wet 38.6 F | – |
| Kerala (Kovalam) (India) | Step 3 climate | P1: dew 25.2 F, HI 37.5 F, wet 82.0 F; P2: dew 26.3 F, HI 39.2 F, wet 83.6 F; P3: dew 26.1 F, HI 36.8 F, wet 91.8 F | – |
| Jaipur (India) | Step 3 climate | P1: high 34.2 F; P2: high 38.1 F, HI 35.8 F; P3: high 40.2 F, HI 39.8 F | – |
| Udaipur (India) | Step 3 climate | P1: high 34.8 F; P2: high 37.7 F, HI 35.4 F; P3: high 38.7 F, HI 38.9 F | – |
| Agra (India) | Step 3 climate | P1: high 34.3 F, typical US AQI > 150; P2: high 38.5 F, HI 37.8 F, typical US AQI > 150; P3: high 40.0 F, HI 42.3 F, typical US AQI > 150 | – |
| Andaman Islands (Havelock) (India) | Step 3 climate | P1: dew 23.0 F; P2: dew 24.2 F, HI 34.1 B, wet 32.5 F; P3: dew 25.0 F, HI 34.2 B, wet 88.2 F | – |
| Kathmandu (Nepal) | Step 3 climate | P1: high 24.6 F, wet 34.3 F; P2: wet 45.7 F; P3: wet 80.7 F | – |
| Paro / Thimphu (Bhutan) | Step 3 climate | P1: high 16.6 F, wet 68.7 F; P2: high 19.1 F, wet 73.6 F; P3: high 21.3 F, wet 93.2 F | – |
| Phuket (Andaman coast) (Thailand) | Step 3 climate | P1: dew 23.8 F, wet 51.3 F; P2: dew 24.4 F, wet 72.1 F; P3: dew 24.4 F, wet 74.3 F | – |
| Krabi / Ao Nang (Andaman coast) (Thailand) | Step 3 climate | P1: high 32.7 B, dew 24.5 F, HI 39.4 F, wet 66.0 F; P2: high 32.6 B, dew 26.0 F, HI 41.6 F, wet 85.0 F; P3: dew 26.2 F, HI 40.0 F, wet 86.4 F | – |
| Koh Samui (Gulf coast) (Thailand) | Step 3 climate | P1: high 25.1 B, dew 20.4 B, wet 39.0 F; P2: high 25.9 B, dew 21.0 B, wet 42.5 F; P3: dew 20.9 B, wet 68.6 F | – |
| Bangkok (Thailand) | Step 3 climate | P1: high 34.4 F, dew 23.0 F, HI 39.9 F, wet 27.0 B; P2: high 35.4 F, dew 23.7 F, HI 42.1 F, wet 39.3 F; P3: high 34.4 F, dew 24.6 F, HI 41.9 F, wet 69.3 F | – |
| Chiang Mai (Thailand) | Step 3 climate | P1: high 36.8 F, HI 38.1 F; P2: high 37.7 F, HI 41.0 F; P3: high 35.1 F, dew 22.8 F, HI 40.5 F, wet 51.8 F | – |
| Hua Hin (Gulf coast) (Thailand) | Step 3 climate | P1: high 34.7 F, dew 22.6 F, HI 40.0 F, wet 39.0 F; P2: high 35.8 F, dew 23.6 F, HI 42.4 F, wet 55.4 F; P3: high 34.2 F, dew 24.6 F, HI 41.6 F, wet 78.9 F | – |
| Koh Chang (eastern Gulf) (Thailand) | Step 3 climate | P1: dew 21.3 F, wet 73.7 F; P2: dew 22.3 F, wet 76.4 F; P3: dew 22.6 F, wet 97.5 F | – |
| Da Nang / Hoi An (Vietnam) | Step 3 climate | P1: dew 23.5 F, wet 36.0 F; P2: dew 25.0 F, HI 36.7 F, wet 34.3 F; P3: high 32.5 B, dew 25.6 F, HI 40.7 F, wet 58.2 F | – |
| Nha Trang (Vietnam) | Step 3 climate | P1: dew 23.3 F, HI 36.1 F, wet 34.3 F; P2: high 33.1 F, dew 24.5 F, HI 40.1 F, wet 49.3 F; P3: high 33.6 F, dew 26.1 F, HI 43.0 F, wet 94.6 F | – |
| Phu Quoc (Vietnam) | Step 3 climate | P1: dew 23.5 F, wet 57.7 F; P2: dew 24.2 F, HI 34.3 B, wet 68.6 F; P3: dew 24.7 F, HI 34.2 B, wet 93.9 F | – |
| Ha Long Bay (Vietnam) | Step 3 climate | P1: high 24.8 F, wet 32.0 F; P2: dew 22.6 F, wet 42.9 F; P3: dew 25.4 F, HI 39.3 F, wet 68.6 F | – |
| Ho Chi Minh City (Vietnam) | Step 3 climate | P1: high 33.6 F, dew 22.3 F, HI 38.1 F, wet 28.7 B; P2: high 34.3 F, dew 23.5 F, HI 40.4 F, wet 47.9 F; P3: high 32.9 B, dew 25.4 F, HI 41.0 F, wet 89.6 F | – |
| Siem Reap (Angkor) (Cambodia) | Step 3 climate | P1: high 34.2 F, dew 22.5 F, HI 39.3 F, wet 35.3 F; P2: high 35.2 F, dew 23.4 F, HI 41.3 F, wet 43.6 F; P3: high 33.6 F, dew 24.7 F, HI 40.9 F, wet 77.1 F | – |
| Luang Prabang (Laos) | Step 3 climate | P1: high 34.0 F, HI 36.5 F; P2: high 34.8 F, dew 23.0 F, HI 40.4 F, wet 45.7 F; P3: high 34.5 F, dew 24.3 F, HI 41.7 F, wet 61.1 F | – |
| Bagan (Myanmar) | Step 1 travel | London: no itinerary found in FlightAware schedules; Melbourne: no itinerary found in FlightAware schedules | – |
| Langkawi (Malaysia) | Step 3 climate | P1: dew 23.4 F, HI 35.0 B, wet 71.3 F; P2: dew 24.5 F, HI 35.9 F, wet 90.0 F; P3: dew 24.7 F, HI 35.6 F, wet 79.6 F | – |
| Penang (Malaysia) | Step 3 climate | P1: high 32.6 B, dew 25.1 F, HI 40.2 F, wet 88.0 F; P2: high 32.6 B, dew 25.9 F, HI 41.4 F, wet 96.4 F; P3: high 32.4 B, dew 25.6 F, HI 40.7 F, wet 83.2 F | – |
| Kota Kinabalu (Borneo) (Malaysia) | Step 3 climate | P1: dew 24.6 F, wet 68.7 F; P2: dew 25.0 F, HI 35.3 F, wet 75.7 F; P3: dew 24.8 F, HI 35.6 F, wet 73.6 F | – |
| Singapore | Step 3 climate | P1: dew 24.9 F, HI 37.7 F, wet 88.0 F; P2: dew 25.6 F, HI 38.6 F, wet 93.6 F; P3: dew 25.9 F, HI 38.7 F, wet 92.9 F | – |
| Bali (south) (Indonesia) | Step 3 climate | P1: dew 24.1 F, wet 74.7 F; P2: dew 24.0 F, wet 52.9 F; P3: dew 23.6 F, wet 59.3 F | – |
| Lombok / Gili Islands (Indonesia) | Step 3 climate | P1: dew 23.9 F, wet 76.0 F; P2: dew 23.6 F, wet 56.8 F; P3: dew 23.3 F, wet 40.0 F | – |
| Labuan Bajo (Komodo) (Indonesia) | Step 3 climate | P1: dew 25.5 F, HI 36.9 F, wet 85.0 F; P2: dew 24.6 F, HI 36.7 F, wet 56.1 F; P3: dew 24.0 F, HI 35.8 F, wet 39.3 F | – |
| Boracay (Philippines) | Step 3 climate | P1: dew 23.5 F, wet 54.7 F; P2: dew 24.3 F, wet 50.7 F; P3: dew 24.7 F, wet 78.6 F | – |
| El Nido (Palawan) (Philippines) | Step 1 travel | London 23.1 h | – |
| Bohol (Panglao) (Philippines) | Step 3 climate | P1: dew 23.4 F, wet 36.0 F; P2: dew 24.0 F, wet 39.6 F; P3: dew 24.4 F, wet 74.3 F | – |
| Hong Kong (Hong Kong (China)) | Step 3 climate | P1: high 23.2 F, wet 36.7 F; P2: dew 21.2 F, wet 57.9 F; P3: dew 24.4 F, HI 34.5 B, wet 73.9 F | – |
| Taipei (Taiwan) | Step 3 climate | P1: high 24.3 F, wet 44.0 F; P2: dew 21.0 B, wet 57.5 F; P3: dew 24.1 F, HI 35.6 F, wet 71.4 F | – |
| Okinawa (Naha) (Japan) | Step 3 climate | P1: high 20.9 F, wet 37.7 F; P2: high 22.5 F, wet 45.7 F; P3: high 25.1 B, dew 22.1 F, wet 50.0 F | – |
| Ishigaki (Japan) | Step 3 climate | P1: high 22.6 F, wet 40.3 F; P2: high 24.5 F, dew 20.9 B, wet 46.8 F; P3: dew 23.6 F, wet 53.2 F | – |
| Tokyo (Japan) | Step 3 climate | P1: high 15.2 F, wet 39.0 F; P2: high 19.5 F, wet 39.3 F; P3: high 23.8 F, wet 40.0 F | – |
| Jeju (South Korea) | Step 3 climate | P1: high 14.8 F, wet 29.0 B; P2: high 18.2 F, wet 28.9 B; P3: high 22.5 F, wet 27.9 B | – |
| Sanya (Hainan) (China) | Step 3 climate | P1: dew 21.2 F; P2: dew 23.5 F, wet 36.8 F; P3: dew 25.1 F, HI 36.2 F, wet 70.4 F | – |
| Los Cabos (Mexico) | Step 3 climate | P1: high 23.6 F; P2: high 24.2 F | P3 |
| La Paz (Baja California Sur) (Mexico) | Step 3 climate | P3: high 33.7 F | P1, P2 |
| Puerto Vallarta (Mexico) | Step 3 climate | P3: high 33.1 F, dew 21.7 F, HI 37.2 F | P1, P2 |
| Huatulco (Oaxaca coast) (Mexico) | Step 1 travel | Melbourne 23.8 h | – |
| Ixtapa / Zihuatanejo (Mexico) | Step 3 climate | P3: high 32.4 B, dew 22.4 F, HI 36.9 F | P1, P2 |
| Cancún (Mexico) | Step 3 climate | P2: dew 21.6 F; P3: dew 23.5 F, HI 34.5 B, wet 50.4 F | P1 |
| Tulum / Playa del Carmen (Mexico) | Step 3 climate | P1: dew 21.1 F; P2: dew 22.2 F, wet 26.8 B; P3: dew 23.8 F, wet 53.2 F | – |
| Mérida (Mexico) | Step 3 climate | P1: high 34.1 F, HI 35.9 F; P2: high 35.4 F, HI 37.9 F; P3: high 35.7 F, dew 21.3 F, HI 39.8 F, wet 28.2 B | – |
| Phoenix / Scottsdale (USA) | Step 3 climate | P3: high 35.0 F | P1, P2 |
| Las Vegas (USA) | Step 3 climate | P1: high 23.2 F | P2, P3 |
| San Diego (USA) | Step 3 climate | P1: high 20.4 F; P2: high 22.3 F; P3: high 22.3 F | – |
| Moab (Arches/Canyonlands) (USA) | Step 3 climate | P1: high 18.8 F; P2: high 23.1 F | P3 |
| Miami Beach (USA) | Step 3 climate | P3: dew 21.3 F, wet 46.4 F | P1, P2 |
| Florida Keys (Key West) (USA) | Step 3 climate | P1: high 24.3 F; P2: high 25.5 B, dew 20.2 B; P3: dew 22.3 F, wet 32.9 F | – |
| Florida Gulf coast (Naples) (USA) | Step 3 climate | P3: dew 20.1 B, wet 38.6 F | P1, P2 |
| Orlando (USA) | Step 3 climate | P3: wet 40.4 F | P1, P2 |
| Hawaii – Honolulu (Waikiki) (USA) | Step 3 climate | P1: high 23.8 F; P2: high 24.1 F; P3: high 24.9 F | – |
| Hawaii – Big Island (Kona) (USA) | Step 3 climate | P1: high 22.6 F, wet 78.0 F; P2: high 22.7 F, wet 86.8 F; P3: high 23.3 F, wet 93.2 F | – |
| Barbados | Step 1 travel | Melbourne 27.7 h | – |
| Antigua (Antigua and Barbuda) | Step 1 travel | Melbourne 29.8 h | – |
| St Lucia | Step 1 travel | Melbourne 30.4 h | – |
| Montego Bay (Jamaica) | Step 3 climate | P1: dew 21.4 F, wet 51.3 F; P2: dew 22.3 F, wet 60.7 F; P3: dew 24.0 F, HI 35.8 F, wet 84.3 F | – |
| Nassau (Bahamas) | Step 3 climate | P1: high 23.9 F; P2: high 24.9 F; P3: dew 22.0 F, wet 38.6 F | – |
| Punta Cana (Dominican Republic) | Step 1 travel | Melbourne 23.9 h | – |
| Aruba (Aruba (Netherlands)) | Step 1 travel | Melbourne 24.8 h | – |
| Varadero (Cuba) | Step 1 travel | Melbourne 28.5 h | – |
| Turks and Caicos (Providenciales) | Step 1 travel | Melbourne 25.6 h | – |
| Guanacaste coast (Costa Rica) | Step 1 travel | London 21.3 h; Melbourne 23.9 h | – |
| Perth (Australia) | Step 3 climate | P2: high 22.9 F; P3: high 20.1 F, wet 28.6 B | P1 |
| Fiji (Nadi / Denarau) | Step 1 travel | London 25.4 h | – |

## Destinations that pass (or are borderline) in more than one period

| Destination | P1 | P2 | P3 |
|---|---|---|---|
| Fujairah east coast (Al Aqah) (United Arab Emirates) | PASS | PASS | FAIL |
| Aqaba (Red Sea coast) (Jordan) | BORDERLINE | BORDERLINE | FAIL |
| Dead Sea (Jordan, Sweimeh resorts) | BORDERLINE | PASS | FAIL |
| Hurghada / El Gouna (Egypt) | BORDERLINE | BORDERLINE | BORDERLINE |
| Cairo / Giza (Egypt) | PASS | PASS | FAIL |
| Kruger (Sabi Sand) (South Africa) | BORDERLINE | BORDERLINE | BORDERLINE |
| La Paz (Baja California Sur) (Mexico) | PASS | PASS | FAIL |
| Puerto Vallarta (Mexico) | PASS | BORDERLINE | FAIL |
| Ixtapa / Zihuatanejo (Mexico) | BORDERLINE | BORDERLINE | FAIL |
| Phoenix / Scottsdale (USA) | PASS | PASS | FAIL |
| Palm Springs (USA) | BORDERLINE | PASS | BORDERLINE |
| Las Vegas (USA) | FAIL | PASS | PASS |
| Miami Beach (USA) | BORDERLINE | BORDERLINE | FAIL |
| Florida Gulf coast (Naples) (USA) | PASS | PASS | FAIL |
| Orlando (USA) | PASS | PASS | FAIL |
| Hawaii – Maui (Wailea) (USA) | BORDERLINE | PASS | PASS |

## Borderline travel times to check in Google Flights

Candidates still in contention (they pass or are borderline at Steps 2 and 3 in at least one period) are listed first. The rest fail another step anyway and are listed for completeness.

| Destination | Origin | Total h | Routing | Itinerary | Still in contention? |
|---|---|---|---|---|---|
| Aqaba (Red Sea coast) | Melbourne | 21.9 | MEL-DXB-AMM + road 311.6 km (UAE409 RJA611) | published | yes |
| Hurghada / El Gouna | Melbourne | 21.2 | MEL-DOH-HRG + road 8.4 km (QTR905 TVS4409) | constructed | yes |
| Luxor | Melbourne | 21.4 | MEL-AUH-CAI-LXR + road 9.9 km (ETD461 ETD711 MSR262) | constructed | yes |
| Aswan | Melbourne | 22.0 | MEL-AUH-CAI-ASW + road 20.9 km (ETD461 ETD711 MSR82) | constructed | yes |
| Ayia Napa / Protaras | Melbourne | 21.0 | MEL-DXB-LCA + road 59.6 km (UAE407 UAE109) | constructed | yes |
| Athens Riviera | Melbourne | 21.1 | MEL-DOH-ATH + road 26.0 km (VOZ7 QTR203) | published | yes |
| Antalya | Melbourne | 22.9 | MEL-DPS-DXB-AYT + road 17.5 km (JST33 UAE369 PGT5171) | constructed | yes |
| Kruger (Sabi Sand) | Melbourne | 22.1 | MEL-PER-JNB-MQP + road 101.2 km (VOZ705 SAA281 LNK823) | constructed | yes |
| Ixtapa / Zihuatanejo | Melbourne | 21.0 | MEL-LAX-ZIH + road 12.3 km (UAL99 SKW3051) | constructed | yes |
| Moab (Arches/Canyonlands) | Melbourne | 21.8 | MEL-LAX-PHX-GJT + road 183.4 km (QFA93 AAL979 SKW6318) | constructed | yes |
| Miami Beach | Melbourne | 21.1 | MEL-DFW-MIA + road 23.8 km (QFA21 AAL1632) | constructed | yes |
| Paphos | Melbourne | 22.0 | MEL-DXB-LCA + road 135.1 km (UAE407 UAE109) | constructed | no (fails another step) |
| Seychelles – Mahé | Melbourne | 21.3 | MEL-CMB-SEZ + road 11.0 km (ALK605 SEY263) | constructed | no (fails another step) |
| Andaman Islands (Havelock) | Melbourne | 22.6 | MEL-SIN-MAA-IXZ + Port Blair (IXZ) -> Haddo jetty by road -> private fast ferry (Makruzz / Nautika / Green Ocean) to Havelock (Swaraj Dweep) -> road to Radhanagar beach area. (TGW39 SIA524 IGO845) | constructed | no (fails another step) |
| Lombok / Gili Islands | London | 21.2 | LGW-SIN-DPS-LOP + Lombok airport (LOP) -> road to Teluk Nara/Teluk Kode (private speedboat) or Bangsal (public/fast boat) -> boat to Gili Trawangan. (SIA309 TGW280 WON1964) | constructed | no (fails another step) |
| Tulum / Playa del Carmen | Melbourne | 21.9 | MEL-DFW-CUN + road 116.0 km (QFA21 AAL1001) | constructed | no (fails another step) |
| Mérida | Melbourne | 21.8 | MEL-SYD-IAH-MID + road 7.7 km (VOZ813 UAL100 UAL1018) | constructed | no (fails another step) |
| Montego Bay | Melbourne | 21.4 | MEL-DFW-MBJ + road 9.6 km (QFA21 AAL2677) | constructed | no (fails another step) |
| Nassau | Melbourne | 22.6 | MEL-SYD-IAH-NAS + road 15.1 km (VOZ813 UAL100 UAL1454) | constructed | no (fails another step) |
| Guanacaste coast | London | 21.3 | LHR-LAX-LIR + road 34.7 km (VIR23 ASA616) | constructed | no (fails another step) |

## Where station data would change the climate verdict

The climate verdicts above use ERA5, the primary source. This section re-runs the Step 3 climate test with the station normals from the Wikipedia weather boxes in place of ERA5, for every candidate that passed Steps 1 and 2.

- **What is swapped.** The station's average high, sunshine and rain-day share are used. Where the station table has no sunshine or rain days, the ERA5 value is kept.
- **What is kept.** Dew point stays at the ERA5 value, because most station tables have none.
- **Heat index.** It is recalculated from the station high and the ERA5 dew point. It uses averaged inputs, not the per-day method, so treat it as indicative.
- **Rain days.** Station rain-day thresholds vary (≥ 0.1, 0.2, 0.25, 0.5 or 1 mm, or ≥ 0.01 in), and some tables do not state one. Any threshold below 1 mm counts more days than the screen's rule, so the station share of wet days is an upper bound in those cases.
- **Air quality.** The AQI rule is not part of this comparison; it is covered below.
- **Status.** This is a sensitivity check. It does not change any verdict in the tables above or in the CSV.

**Fails on ERA5, but passes or is borderline with station normals.** These are not on the shortlist, but they would be if the station figures are closer to the truth. Check them before you rule them out.

| Destination | Period | ERA5 climate | With station normals | High °C | Sun h/day | Wet days % (station threshold) | Heat index °C | Station |
|---|---|---|---|---|---|---|---|---|
| Cairo / Giza | P3 | FAIL | BORDERLINE | 34.0 → 32.9 | 13.0 → 10.9 | 0 → 2 (1.0 mm) | 32.5 → 31.3 | Cairo (Cairo International Airport), 1991–2020 normals |
| Paphos | P3 | FAIL | BORDERLINE | 23.2 → 25.8 | 13.3 → 11.3 | 7 → no data (unspecified) | 23.2 → 25.8 | Paphos (Paphos International Airport) (1991–2020) |
| Cape Town | P1 | FAIL | BORDERLINE | 24.5 → 25.1 | 10.7 → 8.8 | 14 → 11 (0.1 mm) | 24.2 → 24.9 | Cape Town (Cape Town International Airport) (1991–2020 normals) |
| Durban / Umhlanga | P2 | FAIL | BORDERLINE | 25.9 → 25.8 | 9.0 → 7.0 | 28 → 18 (1.0 mm) | 26.7 → 26.1 | Durban (Durban International Airport) (1991–2020 normals, extremes 1961–1990) |
| Mauritius north-west (Grand Baie / Flic en Flac) | P3 | FAIL | PASS | 25.1 → 28.8 | 10.2 → 7.7 | 44 → 18 (1.0 mm) | 25.6 → 30.3 | Port Louis |
| Mauritius east (Belle Mare) | P3 | FAIL | PASS | 25.3 → 28.8 | 10.2 → 7.7 | 44 → 18 (1.0 mm) | 25.9 → 30.4 | Port Louis |
| Kathmandu | P1 | FAIL | PASS | 24.6 → 27.0 | 11.2 → 7.6 | 34 → 16 (1.0 mm) | 24.1 → 26.8 | Kathmandu (Tribhuvan International Airport), elevation 1337 m (1991–2020 normals, extremes 1968–present) |
| Kathmandu | P2 | FAIL | BORDERLINE | 26.7 → 28.8 | 11.6 → 7.7 | 46 → 26 (1.0 mm) | 26.2 → 28.2 | Kathmandu (Tribhuvan International Airport), elevation 1337 m (1991–2020 normals, extremes 1968–present) |
| Koh Samui (Gulf coast) | P1 | FAIL | BORDERLINE | 25.1 → 31.0 | 10.7 → 7.3 | 39 → 17 (1.0 mm) | 25.6 → 33.3 | Ko Samui (1991–2020, extremes 1968-present) |
| Los Cabos | P1 | FAIL | PASS | 23.6 → 30.0 | 11.6 → no data | 0 → 0 (0.1 mm) | 23.3 → 29.0 | San José del Cabo (1991-2020) |
| Los Cabos | P2 | FAIL | PASS | 24.2 → 31.2 | 12.1 → no data | 0 → 0 (0.1 mm) | 24.0 → 30.2 | San José del Cabo (1991-2020) |
| Florida Keys (Key West) | P1 | FAIL | PASS | 24.3 → 27.1 | 11.4 → 10.3 | 12 → 15 (0.01 in) | 24.8 → 28.4 | Key West Int'l, Florida (1991–2020 normals, extremes 1872−present) |
| Florida Keys (Key West) | P2 | FAIL | BORDERLINE | 25.5 → 28.6 | 12.0 → 10.9 | 17 → 17 (0.01 in) | 26.4 → 30.4 | Key West Int'l, Florida (1991–2020 normals, extremes 1872−present) |
| Hawaii – Honolulu (Waikiki) | P1 | FAIL | BORDERLINE | 23.8 → 27.7 | 11.1 → 8.4 | 14 → 27 (0.01 in) | 24.0 → 28.7 | Wikipedia article 'Honolulu' (table names no station) |
| Hawaii – Honolulu (Waikiki) | P2 | FAIL | PASS | 24.1 → 28.6 | 11.9 → 8.6 | 15 → 24 (0.01 in) | 24.4 → 29.8 | Wikipedia article 'Honolulu' (table names no station) |
| Hawaii – Honolulu (Waikiki) | P3 | FAIL | PASS | 24.9 → 29.6 | 12.4 → 9.2 | 8 → 20 (0.01 in) | 25.3 → 31.2 | Wikipedia article 'Honolulu' (table names no station) |
| Hawaii – Big Island (Kona) | P1 | FAIL | PASS | 22.6 → 28.1 | 11.2 → no data | 78 → 15 (0.01 in) | 22.9 → 29.0 | Kona International Airport (1991–2020 normals, extremes 1998–present) |
| Hawaii – Big Island (Kona) | P2 | FAIL | PASS | 22.7 → 28.5 | 11.7 → no data | 87 → 15 (0.01 in) | 23.1 → 29.7 | Kona International Airport (1991–2020 normals, extremes 1998–present) |
| Hawaii – Big Island (Kona) | P3 | FAIL | PASS | 23.3 → 29.0 | 12.2 → no data | 93 → 18 (0.01 in) | 23.7 → 30.6 | Kona International Airport (1991–2020 normals, extremes 1998–present) |
| Nassau | P1 | FAIL | PASS | 23.9 → 27.8 | 11.3 → 8.6 | 19 → 21 (1.0 mm) | 24.2 → 28.9 | Wikipedia article 'Nassau, Bahamas' (table names no station) |
| Nassau | P2 | FAIL | BORDERLINE | 24.9 → 29.1 | 11.8 → 9.3 | 24 → 26 (1.0 mm) | 25.6 → 30.7 | Wikipedia article 'Nassau, Bahamas' (table names no station) |
| Perth | P2 | FAIL | BORDERLINE | 22.9 → 25.1 | 9.7 → 7.9 | 16 → 19 (1 mm) | 22.5 → 24.8 | Perth Metro |

22 candidate-periods.

**On the shortlist on ERA5, but fails with station normals.** These need a second look before you commit.

| Destination | Period | ERA5 climate | With station normals | High °C | Sun h/day | Wet days % (station threshold) | Heat index °C | Station |
|---|---|---|---|---|---|---|---|---|
| Fujairah east coast (Al Aqah) | P2 | PASS | FAIL | 31.9 → 35.1 | 12.0 → no data | 1 → 6 (1 mm) | 32.0 → 35.1 | Fujairah International Airport (1991–2020) |
| Durban / Umhlanga | P3 | BORDERLINE | FAIL | 25.3 → 24.5 | 9.2 → 7.3 | 15 → 12 (1.0 mm) | 25.2 → 24.5 | Durban (Durban International Airport) (1991–2020 normals, extremes 1961–1990) |
| Los Cabos | P3 | BORDERLINE | FAIL | 25.1 → 33.1 | 12.5 → no data | 1 → 0 (0.1 mm) | 25.1 → 32.5 | San José del Cabo (1991-2020) |
| Ixtapa / Zihuatanejo | P2 | PASS | FAIL | 31.8 → 32.5 | 12.0 → no data | 0 → 1 (0.1 mm) | 33.8 → 34.5 | Ixtapa-Zihuatanejo (1951–2010) |
| Palm Springs | P3 | BORDERLINE | FAIL | 32.7 → 36.2 | 13.3 → no data | 4 → 1 (unspecified) | 30.8 → 33.8 | Palm Springs, California (1991–2020 normals, extremes 1922–present) |
| Las Vegas | P3 | PASS | FAIL | 31.7 → 33.1 | 13.4 → 12.8 | 3 → 3 (0.01 in) | 29.3 → 30.4 | Harry Reid International Airport (Paradise, Nevada), 1991–2020 normals, extremes 1937–present |
| Hawaii – Maui (Wailea) | P1 | BORDERLINE | FAIL | 25.8 → 28.7 | 11.1 → 7.8 | 22 → 31 (0.01 in) | 26.0 → 29.0 | Kahului Airport, Hawaii (1991−2020 normals, extremes 1905−present) |

7 candidate-periods.

**Stays on the shortlist, but moves between PASS and BORDERLINE.**

| Destination | Period | ERA5 climate | With station normals | High °C | Sun h/day | Wet days % (station threshold) | Heat index °C | Station |
|---|---|---|---|---|---|---|---|---|
| Ras Al Khaimah (Al Marjan beaches) | P1 | PASS | BORDERLINE | 29.5 → 32.5 | 10.8 → 8.6 | 7 → 10 (1 mm) | 29.1 → 31.6 | Ras Al Khaimah International Airport (1991–2020) |
| Muscat coast | P1 | BORDERLINE | PASS | 32.5 → 31.4 | 11.2 → 9.3 | 6 → no data (unspecified) | 31.8 → 30.4 | Muscat (Muscat International Airport) (1991–2020 normals, extremes 1961–1990) |
| Musandam (Khasab) | P1 | PASS | BORDERLINE | 31.1 → 32.2 | 10.8 → no data | 10 → no data (unspecified) | 30.3 → 31.0 | (Khasab Airport) (1991–2020 normals and extremes 2005–2022) |
| Dead Sea (Jordan, Sweimeh resorts) | P1 | BORDERLINE | PASS | 25.3 → 26.8 | 11.1 → no data | 13 → 7 (unspecified) | 24.8 → 26.7 | Wikipedia article 'Dead Sea' (table names no station) |
| Cairo / Giza | P1 | PASS | BORDERLINE | 26.2 → 25.5 | 11.3 → 9.1 | 1 → 4 (1.0 mm) | 25.1 → 24.8 | Cairo (Cairo International Airport), 1991–2020 normals |
| Athens Riviera | P3 | PASS | BORDERLINE | 28.1 → 25.7 | 12.8 → 9.9 | 19 → 18 (unspecified) | 27.4 → 25.4 | Wikipedia article 'Elliniko' (table names no station) |
| La Paz (Baja California Sur) | P2 | PASS | BORDERLINE | 31.5 → 33.0 | 12.1 → 9.9 | 0 → 1 (0.1 mm) | 29.9 → 31.0 | La Paz (1991–2020, extremes 1940–present) |
| Puerto Vallarta | P2 | BORDERLINE | PASS | 32.2 → 28.2 | 12.0 → no data | 0 → 1 (0.1 mm) | 33.4 → 29.1 | Puerto Vallarta, Jalisco, Mexico |
| Palm Springs | P1 | BORDERLINE | PASS | 25.9 → 28.3 | 11.5 → no data | 8 → 5 (unspecified) | 24.5 → 26.9 | Palm Springs, California (1991–2020 normals, extremes 1922–present) |
| Miami Beach | P2 | BORDERLINE | PASS | 26.9 → 26.9 | 11.8 → no data | 28 → 22 (0.01 in) | 27.9 → 27.9 | Miami Beach, 1991−2020 normals |
| Hawaii – Maui (Wailea) | P2 | PASS | BORDERLINE | 26.4 → 29.5 | 11.7 → 8.1 | 15 → 26 (0.01 in) | 26.7 → 29.8 | Kahului Airport, Hawaii (1991−2020 normals, extremes 1905−present) |

11 candidate-periods.

**Station tables not found:** Boracay, Koh Chang (eastern Gulf), Nha Trang.


## Results over the air-quality limit

Every result for a candidate that passed Steps 1 and 2, where the typical (mean) US AQI is above 150. Only Salalah P1 fails on air quality alone; the others also fail on climate.

| Destination | Period | ERA5 climate verdict | Mean US AQI (CAMS, 2023–2026) | Days with peak AQI > 150 |
|---|---|---|---|---|
| Salalah | P1 | PASS | 189 | 32% |
| Aswan | P3 | FAIL | 157 | 43% |
| Agra | P1 | FAIL | 323 | 87% |
| Agra | P2 | FAIL | 374 | 75% |
| Agra | P3 | FAIL | 449 | 75% |

The AQI is a CAMS model estimate. At Salalah and Aswan it is driven mostly by dust, and it varies widely between years (see Methods). Salalah in P1 would be on the shortlist apart from this rule.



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
