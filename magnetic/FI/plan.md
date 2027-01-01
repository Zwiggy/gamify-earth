# The plan, written before looking at the results (1 January 2027)

A compass needle is never quite still. The Earth's own field drifts over years. Every day the Sun's light makes electric currents about 100 km up, and they pull the needle a little. **Does the Moon pull it too?**

**Seen so far:** how many readings each station has in each month, and the middle value of each part of the field for each month, which shows that stations sometimes changed their zero. The aurora layer already used the north part of the field from these stations, to find hours with a big swing. Nothing has been worked out here about the Moon, the daily rhythm, the compass direction or the seasons since 1932.

**Data:** the north, east and down parts of the field at ten stations of the Finnish Meteorological Institute, every ten minutes, June 2020 to December 2026 (CC BY 4.0). Storm strength Kp, every three hours since 1932 (GFZ, CC BY 4.0). The Sun's daily radio strength at 10.7 cm (F10.7), which follows its ultraviolet light. The world model of the Earth's own field, IGRF-14, 1900-2030.

**The south** means Nurmijärvi, Hankasalmi, Mekrijärvi and Oulujärvi, the four stations farthest from the aurora. Tests 1 and 2 use these, and the east part of the field, which is what turns a compass.

## 1. Main test: does the Moon move the compass?
- The Moon comes back to the same place in the sky after 24 hours 50 minutes, and its tide comes twice in that time: every 12.4206 hours.
- Each reading becomes its change from the reading ten minutes before, so a station's zero does not matter. Changes over 20 nT in ten minutes are left out, and so are three-hour spells with Kp of 4 or more.
- The average rhythm of the solar day is taken away for each calendar month of each year, station by station. Then the stations are averaged.
- **Number:** the strength of the 12.4206-hour wave.
- **Chance:** the strength at 400 nearby periods that no tide has, within 0.03 cycles a day on each side, leaving out the nearest 0.002 and any known tide. **Needed: stronger than all but 5 %** of them.
- Checks: each of the four stations alone, the first and second half of the years, and a made-up Moon wave of 0.25, 0.5 and 1 nT put into the data to show what the test can find.
- A Moon wave would not say whether the air or the sea carries it. Salt water moving with the tide makes a field too.

## 2. Does the needle swing more in the day when the Sun is stronger?
- The day's swing: the mean of the east part at 05:00-08:00 UTC minus the mean at 10:30-13:30 UTC. Only days when Kp stays at 3 or less. Mean of the four stations, at least two of them.
- The Sun got stronger from 2020 to 2024, and the seasons change too. So both the swing and F10.7 are first compared with their own average over the 81 days around. What is left is the Sun's 27-day turn.
- Rank correlation of the swing with F10.7 of the same day. Chance: F10.7 moved by every whole number of days from 60 upwards. Needed: under 1 %.

## 3. Are spring and autumn stormier than midsummer and midwinter?
The aurora layer found it in six of seven years, which did not settle it. Here the whole Kp list is used.
- For each year 1932-2026, the share of three-hour spells with Kp of 5 or more: March, April, September and October against June, July, December and January.
- Chance: the two groups of months swapped at random year by year, 10,000 times. Needed: under 1 %. Kp comes from stations around the world, so this is about the Earth, not only Finland.

## Described only
- How far the compass points from true north at each station, how fast that changes, and whether it agrees with the world model. Only quiet spells (Kp of 1 or less), and only unbroken stretches of at least three years without a jump of 20 nT from one month to the next.
- The strength of the field at each station.
- The biggest turn of the compass within an hour at each station.
- The rhythm of the day, by month.

Changes made after seeing results will be told in test.md.
