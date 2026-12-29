# Singapore: official lightning detection archive

*This came first: skyecraft92 found the open archive and checked four full days of 2025. The map one folder up covers all of 2026, from the same source. Moved here in review with only the paths changed.*

Data source: National Environment Agency (NEA) / Meteorological Service Singapore (MSS), [Lightning Observation](https://data.gov.sg/datasets/d_08238953fe0f6dd13f10714ebfbcb9f9/view), accessed 2026-12-28, under the [Singapore Open Data Licence v1.0](https://data.gov.sg/open-data-licence). Converted and geographically filtered for this project. No sponsorship or endorsement implied.

The API handles SGT calendar days; this fetcher uses start inclusive/end exclusive SGT dates, exporting UTC. API responses contain individual geolocated lightning detections with G/C classification. The raw pages are unchanged in an external content-addressed cache. Each day follows pagination until there is no continuation token. The public API limit is [six calls per ten seconds](https://guide.data.gov.sg/developer-guide/api-overview/api-rate-limits); the script limits the whole process to that rate, with max four requests outstanding. Do not run multiple simultaneous instances against the API. Failed requests are delayed; authorization/forbidden/not-found errors are not bypassed.

On 2026-12-28 the historical daily endpoint returned 25 two-minute batches per page. A complete 61-day inter-monsoon season with normal two-minute updates is approximately 1,769 requests, with a minimum time of roughly 49 minutes at the public rate limit. The official bulk poll-download returned a link but the file request returned HTTP 403; no further attempt was made to bypass it. The agency also offers paid/custom extraction, not used.

## Reproduce

```sh
export SG_CACHE=/tmp/sg-lightning-cache
python3 countries/SG/first-source/fetch.py 2025-04-01 2025-06-01 /tmp/sg-regional.csv
python3 countries/SG/first-source/prepare.py /tmp/sg-country.csv /tmp/sg-regional.csv
```

The optional `--sample-days` flag retrieves the first, middle and final local calendar days only. It is provided for testing and is not a replacement for a full season. Reuse the same cache to resume without fetching completed pages again. Keep the full CSV and cache out of the repository.

Data accuracy according to the catalogue: five sensors, 200 m–2 km nominal ground position accuracy, approximately 2 km cloud accuracy, estimated ground detection efficiency 90–95% when all sensors are operating. Exact per-reading current, errors and sensor health are not supplied. The official [weather systems page](https://www.weather.gov.sg/learn_weather_systems/) identifies April–May and October–November as peak lightning periods.

## Verified sample (not a whole season)

Four local calendar dates (2025-04-01, 2025-04-15, 2025-05-01, 2025-05-31) were completely paginated:

| SGT batch date | Pages | Unique regional detections | Repeated event tuples | Singapore ground | Singapore cloud |
|---|---:|---:|---:|---:|---:|
| Apr 1 | 29 | 1,547 | 15 | 0 | 0 |
| Apr 15 | 30 | 163,197 | 11,888 | 596 | 73,701 |
| May 1 | 29 | 66,533 | 2,702 | 204 | 20,377 |
| May 31 | 29 | 81,637 | 4,245 | 103 | 27,058 |
| Total | 117 | 312,914 | 18,850 | 903 | 121,136 |

All four days returned 720 distinct two-minute record batches each. The total is 331,764 raw readings, 312,914 unique full-precision time/location/class tuples; all counts describe detections, not distinct flashes. One regional cloud reading in the May 1 batch has an April 30 event timestamp; event timestamps, not batch timestamps, are used in CSV. Deduplicate before truncating timestamps to whole UTC seconds. The in-country classification uses the project's simplified polygon, not a legal maritime boundary.

The committed 1,000-row sample is deliberately balanced (500 ground, 500 cloud), with evenly spaced time-order positions in each class, across the three dates with in-country data. It is not proportional to the actual distribution of class counts. The class ratio from the sample must not be used to estimate a physical cloud/ground flash ratio. The extremely numerous cloud detections could include many pulses from the same flash; the API does not publish a flash identifier.

Reproduce the same four-day sample (reuse SG_CACHE):

```sh
python3 countries/SG/first-source/fetch.py 2025-04-01 2025-06-01 /tmp/sg-three.csv --sample-days
python3 countries/SG/first-source/fetch.py 2025-04-15 2025-04-16 /tmp/sg-apr15.csv
python3 countries/SG/first-source/prepare.py /tmp/sg-country.csv /tmp/sg-three.csv /tmp/sg-apr15.csv
```

**Level 2 only:** the sample verifies the direct source and processing, but it is not a complete lightning season. Do not create a Level 3 grid or make a national density claim until the full season finishes. A physical ground-structure test requires the full season and a chance control; do not interpret the sample alone as a tested map.
