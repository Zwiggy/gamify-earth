# Has Estonia's sea warmed?

**In short:** settled, in May, June, August and September. **In August the surface has warmed by about 0.43 °C every ten years since 1963** (range 0.12 to 0.61, chance does as well 3.8% of the time), in June by about 0.44 °C every ten years since 1962 (0.20 to 0.60, chance 0.08%), in May by about 0.50 since 1964 (0.08 to 0.72, chance 0.2%) and in September by about 0.72 since 1966 (0.43 to 1.10, chance 4.2%). July (+0.38, chance 5.7%) and October (+1.19, coastal stations only 2012-2026, chance 17%) lean warm but are **not settled**. The coastal stations alone, 2012-2026, settle nothing in any month; the long profile record carries the result, and the stations extend it to 2026.

![Each August against the average one](warming.png)

9,164 profile station days in Estonia's water (1953-2025: 7,693 SeaDataCloud Baltic aggregation via Ifremer and 1,471 new EMODnet Chemistry values, overlap removed, see [quality](quality.md)) and 76,329 coastal station days (2012-2026). Every place is compared only with itself, so it does not matter that places come and go: one value per place, year and month, split into place, year and day of the month. Places are 0.1-degree squares for profiles and stations for the coastal network. A place needs that month in at least 5 years, a year at least 3 places. The slope is the middle of all slopes between pairs of years, against 10,000 shuffles of whole five-year blocks, because warm years come in runs.

| Month | Years | Places | Degrees per ten years | Range | How often chance does as well | |
|---|---|---|---|---|---|---|
| **May** | 1964-2026 | 53 | **+0.50** | 0.08 to 0.72 | **0.2%** | **yes** |
| **June** | 1962-2026 | 46 | **+0.44** | 0.20 to 0.60 | **0.08%** | **yes** |
| July | 1963-2026 | 35 | +0.38 | 0.26 to 0.65 | 5.7% | not settled |
| **August (main test)** | 1963-2026 | 54 | **+0.43** | 0.12 to 0.61 | **3.8%** | **yes** |
| **September** | 1966-2026 | 22 | **+0.72** | 0.43 to 1.10 | **4.2%** | **yes** |
| October | 2012-2026 | 15 | +1.19 | 0.37 to 2.34 | 17% | not settled, coastal only |

**Each source on its own, August:** profiles only +0.48 °C per ten years, 1963-2025, 39 places, chance 4.0%. Coastal stations only +0.02, 2012-2026, chance 100%: fifteen Augusts cannot settle a trend of this size, which is a statement about power, not evidence against warming. June profiles only +0.46, chance 0.3%.

**Checks**
- Without the first ten years August is +0.56 (chance 0.1%). Without the last ten it is +0.49 but chance 8.9%, not settled at that cut: the recent warm Augusts carry part of the August result, and that is said plainly.
- Places with at least 3 Augusts instead of 5: +0.51, chance 0.06%. At least 8: +0.44, chance 2.6%, settled at that stricter cut too, on 32 places.
- Only the best quality flag (1) for SeaDataCloud profiles, plus the coastal stations (EMODnet values carry no flag in the download, so they are left out of this check): +0.29, chance 4.4%. The direction holds, the size is smaller; flag 2 is "probably good" and most of the older record carries it, so dropping it also drops years.
- **Gulf of Riga against Gulf of Finland, August profiles:** the Riga side is warmer by 0.87 °C after year and day of month are taken out (range 0.07 to 1.43 resampling whole years; raw means 18.35 °C on 147 values against 17.09 °C on 962). The range only just clears zero and the Riga side is thin, so call it leaning, not settled.

**What this does not settle.** It does not say why the sea has warmed. If sampling hour, depth mix or thermometers changed over 60 years, part of the change could come from that. Profiles and harbour stations measure different water, and they overlap in place and day only 33 times within 10 km (median difference +0.35 °C, [quality](quality.md)), so the join between them rests on each place being compared with itself, not on the two agreeing. July's slope is nearly August's but on fewer usable years; quoting it without its chance would overstate it.

**Run it again:** `fetch_profiles.py`, `fetch_emodnet.py`, `merge_profiles.py`, `fetch.py`, then `test.py` and `make_squares.py`. All numbers: [result.json](result.json).

Data credit: Keskkonnaagentuur (CC BY 4.0); SeaDataCloud/SeaDataNet Baltic aggregation via Ifremer, including the Department of Marine Systems at Tallinn University of Technology; EMODnet Chemistry (CC BY 4.0) — "This resource was generated in the framework of EMODnet Chemistry, under the support of DG MARE Call for Tender CINEA/2024/OP/0006/European Marine Observation and Data Network (EMODnet) - Lot 4 - Chemistry", DOI 10.13120/a054c4a1-2bbe-4b85-858a-23dbffe55ff2.
