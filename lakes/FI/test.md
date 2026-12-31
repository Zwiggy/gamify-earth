# Have Finland's lakes warmed?

**Yes. In August the surface has warmed by about 0.25 °C every ten years since 1945,** about 2 °C along the line. Chance does as well 0.11 % of the time. The rules were [written down and published](plan.md) before any trend was looked at.

![Each August against the average one](warming.png)

Every place is compared only with itself, so it does not matter that places come and go.

| Month | Years | Places | Degrees per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **August (main test)** | 1945-2026 | 64 | **+0.25** | **0.11 %** | under 5 % | **yes** |
| August, boat samples | 1962-2026 | 2,337 | +0.34 | 0.22 % | under 1 % | yes |
| May | 1945-2026 | 56 | +0.40 | 0.01 % | under 1 % | yes |
| June | 1945-2026 | 63 | +0.21 | 1.4 % | under 1 % | **not enough** |
| July | 1945-2026 | 63 | +0.21 | 4.5 % | under 1 % | **not enough** |
| September | 1945-2026 | 64 | +0.32 | 0.08 % | under 1 % | yes |
| October | 1945-2026 | 62 | +0.32 | 0.41 % | under 1 % | yes |

All months point the same way. June and July did not reach the limit set for them.

**Two separate sets of measurements agree.** The daily readings by the shore and the samples from boats were taken at different places. Over the 65 Augusts they share, their ups and downs follow each other almost exactly (correlation 0.98).

**Described, not tested:** lakes alone +0.20, rivers alone +0.32; south of 64 degrees +0.20, north of it +0.25. These series start in different years, so do not compare them directly.

**Checks**
- Without the first ten of the years: +0.32. Without the last ten: +0.26. So it does not hang on either end.
- Made-up years with no warming passed 4.5 % of the time, near the 5 % they should. Made-up years with 0.2 °C per ten years were found 82 % of the time.
- 1951-1960 is missing: fewer than 8 places were measured in those Augusts.

**What this does not settle.** It does not say why the lakes have warmed. Clearer or darker water, changes in how lakes and rivers are regulated, and new thermometers can all play a part. The oldest record, Saimaa at Lauritsala, starts in 1916, but one place is too few to speak for the country.

**Run it again:** `fetch.py`, `fetch_samples.py`, then `test.py`. All numbers: [result.json](result.json).
