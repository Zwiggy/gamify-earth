# Has Finland's sea warmed?

**Yes. In August the surface has warmed by about 0.34 °C every ten years since 1967,** about 2 °C along the line. Chance does as well 1.8 % of the time. The rules were [written down and published](plan.md) before any trend was looked at.

![Each August against the average one](warming.png)

230,642 hand samples from the top metre of the sea. Every place is compared only with itself, so it does not matter that places come and go.

| Month | Years | Places | Degrees per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **August (main test)** | 1967-2026 | 1,146 | **+0.34** | **1.8 %** | under 5 % | **yes** |
| May | 1973-2026 | 469 | +0.51 | 0.05 % | under 1 % | yes |
| June | 1964-2026 | 625 | +0.37 | 0.08 % | under 1 % | yes |
| July | 1967-2026 | 794 | +0.35 | 2.5 % | under 1 % | **not enough** |
| September | 1974-2026 | 450 | +0.72 | 0.02 % | under 1 % | yes |
| October | 1972-2026 | 384 | +0.51 | 0.01 % | under 1 % | yes |

All six months point the same way. July varies so much from year to year that it did not reach the limit set for it. September warmed the most, so the warm season now lasts longer.

**By area, August (described, not tested):** Gulf of Finland +0.37, Archipelago Sea +0.43, Bothnian Sea +0.46, Bothnian Bay and the Quark +0.53. These series start between 1971 and 1974 and each is fitted on its own places, so do not compare them directly with the figure for the whole sea.

**Checks**
- Without the first ten years: +0.49. Without the last ten: +0.44. So it does not hang on either end.
- Made-up years with no warming passed 7.5 % of the time, near the 5 % they should. Made-up years with 0.3 °C per ten years were found 69 % of the time.
- The hand samples agree with the automatic stations ([quality](quality.md)).

**What this does not settle.** It does not say why the sea has warmed. If the hour of sampling or the thermometers changed over 60 years, part of the change could come from that. The samples are mostly from the coast, so the open sea may differ.

**Run it again:** `fetch_samples.py`, `fetch.py`, then `test.py`. All numbers: [result.json](result.json).
