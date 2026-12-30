# Day, night and eclipse lightning

Lightning seen from space by the camera on the US weather satellites GOES-16 and GOES-19. It covers the Americas and the Atlantic, and counts flashes in clouds and to the ground together. The rules were [written down](plan.md) before any result.

## Day and night: over land the afternoon rules, over the sea it hardly matters

![Lightning by the hour and by the height of the Sun](daynight.png)

316,199 flashes, from 1,454 samples of 20 seconds spread over 2024.

- **Over land, lightning peaks between 3 and 5 in the afternoon** by the Sun's own clock. It is then about 13 times as common as at its lowest, around 9 to 10 in the morning.
- **Over the sea it is nearly even,** a little more common at night and before sunrise.
- **55 % of all flashes came by day.** The true share is probably higher, because the camera misses more flashes by day, when clouds are bright. For the same reason the small night-time lead over the sea may be the camera's doing.

"Land" is every one-degree square whose middle is on land, among squares that had at least one flash.

## Eclipses of the Sun: no answer yet
**Seven eclipses show no clear change, but this test was too weak to find one.** To check it, half of the eclipse flashes were removed on purpose, and the test did not notice that either.

Flashes where the Moon hid at least half of the Sun, against the same places and times on the five days before and after:

| Eclipse | Eclipse day | Other days, middle value | Other days, lowest to highest |
|---|---|---|---|
| 2 July 2019 | 6 | 2 | 0 to 344 |
| 14 December 2020 | 18 | 172 | 5 to 712 |
| 10 June 2021 | 92 | 28 | 6 to 127 |
| 14 October 2023 | 16,101 | 9,379 | 7,192 to 11,976 |
| 8 April 2024 | 750 | 96 | 1 to 1,343 |
| 2 October 2024 | 0 | 0 | 0 to 24 |
| 12 August 2026 | 0 | 8 | 0 to 44 |

- Together, six eclipses with enough lightning: chance alone does as well 26 % of the time. The hour after the shadow: 45 %.
- One day's weather swamps everything. Most of these shadows crossed places and seasons with little lightning.
- **14 October 2023 stands out:** more flashes than on any of the ten other days. One of seven doing that is not surprising, so it is a hint to follow, not a finding.

## Eclipses of the Moon: nothing, as expected
Six eclipses, and chance does as well 85 % of the time. Moonlight has no known way to change lightning, so this was a check that the method does not find things that are not there.

## What would settle it
More eclipses over stormy land, compared with the weather of the same day. The total eclipse of [2 August 2027](https://esaruoho.github.io/gamify-earth/#ECLIPSE-2027-08-02) crosses North Africa and Arabia, which these satellites do not see. National networks or the European satellite could.

## Run it again
`fetch.py` picks 3 GB out of [NOAA's open archive](https://registry.opendata.aws/noaa-goes/) and keeps time, place and size of each flash. `test.py` makes [result.json](result.json) and the picture; `--fake` runs the check with half of the flashes removed. Sun and Moon: [Astronomy Engine](https://github.com/cosinekitty/astronomy) by Don Cross, MIT. Data: NOAA GOES GLM.
