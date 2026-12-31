# Does the spring flood come earlier in Finland's rivers? The plan, written before any trend was looked at
31 December 2026. The idea and the first list of traps came from Zwiggy ([#102](https://github.com/esaruoho/gamify-earth/issues/102)).

**Data:** daily flow in cubic metres a second at 686 places, from 1847, from the hydrology service of the Finnish Environment Institute (Syke).

When this was written, only counts, names, first and last days, and the meaning of the marks had been seen. **But the answer is not new to us:** [Lintunen and others (2024)](https://doi.org/10.1016/j.ejrh.2024.101749) report that high flows come earlier at 21 of 36 stations. This test asks whether that holds with our own method and with the years up to 2026.

**The biggest trap is the dams.** Where a river is regulated, people decide when the water comes. The main test therefore uses only the 36 stations that Lintunen and others chose as unregulated. The list is theirs, made before this test. Where the service has split one of them into an older and a newer series, both are used, as separate places. All other places are only described, as "may be regulated".

**The yearly figure** is made as for [the lakes' ice](../../ice/FI/plan.md): each place is compared only with itself, so moving a gauge or changing its zero cannot make a trend. Places with at least 20 years, years with at least 8 places.

**Main test: the middle of the half-year's water.** The day by which half of the water of January to June has gone by. It uses every day of the half-year, so one strange day cannot move it much. The middle of all slopes between pairs of years, against 10,000 shuffles of five-year blocks. Two-sided, 5 %.

**Second,** each needing under 1 %:
- the day of the highest flow between 1 January and 30 June;
- the height of that flow, in percent of the place's own average;
- winter's flow, December to February, in percent of the place's own average winter;
- the lowest seven-day flow of June to September, in the same way;
- the whole year's flow, in the same way.

**Third, only described:** the Tornio river at Karunki alone, since 1911; places south and north of 64 degrees; the places that may be regulated.

**What counts:** a year needs at least 90 % of the days of the period in question. Values marked as possibly wrong, or as worked out by a model, go out. 2026 counts only for periods that are over.

**Other traps:** flow is mostly worked out from the water level, and ice in the river lifts the level without more water. That can make winter flows too large, in cold winters most of all.

**Checks:** without the first ten years and without the last ten; made-up years with and without a change.

## Added on 31 December 2026, after looking for faults and before looking at any trend
- **Lone days:** at the unregulated places, a day under a third of both the day before and the day after, or over five times both, is left out (and at least 3 m³/s off). On four days around 1 December 2025 the Teno shows 539 m³/s between days of 74.
- At other places such days stay: a power station can really stop for a day.

## Added on 31 December 2026, after the first results
- **Filled-in stretches:** over long gaps the service draws a straight line (its mark 1). Such stretches of more than 30 days are now left out. The main result did not change: 1.59 days earlier every ten years, before and after.
