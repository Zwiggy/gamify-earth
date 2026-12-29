# North Korea (KP): source found; access not completed

*This is the search that came first, by skyecraft92. The map was drawn in review from FLASHMAP, whose open record is https://zenodo.org/records/18925362 ; see [quality.md](quality.md). NASA's source below is still worth fetching by someone with a login, as a third witness.*

Checked 2026-12-28. **Level 1 only.** No lightning sample, count, grid, map,
quality report or ground-feature test is claimed.

## Reproducible NASA route

- [NASA data catalogue](https://data.nasa.gov/dataset/quality-controlled-lightning-imaging-sensor-lis-on-international-space-station-iss-science)
  identifies the quality-controlled ISS LIS science product V3 (2017-03-01 to
  2023-11-16; latitude extent ±55°; DOI [10.5067/LIS/ISSLIS/DATA114](https://doi.org/10.5067/LIS/ISSLIS/DATA114)).
  Its public metadata explicitly links to the [U.S. government works policy](https://www.usa.gov/government-works).
  This is not a claim that all NASA website material is unrestricted; cite
  the specific dataset and do not imply endorsement.
- [CMR Search API](https://cmr.earthdata.nasa.gov/search/site/docs/search/api.html)
  returned 4,158 candidate granule records intersecting a padded KP bounding
  box (124°E, 37.6°N, 131°E, 43.1°N) during 2022-05-01 to 2022-10-01.
  The complete metadata search returned **2,079 distinct NetCDF candidates**,
  about 8,567 MB according to catalogue sizes; the remaining records are HDF
  variants. These are orbit files, not flash counts or proof each file
  directly observed KP. Broad orbit envelopes produce false-positive spatial
  matches. Filter by actual flash coordinates.
- Reproduce the anonymous metadata query (three sequential paginated calls;
  verified complete against CMR-Hits):

      python3 countries/KP/discover.py 2022-05-01 2022-10-01 /tmp/kp-manifest.json

  Keep this manifest outside the repository. The program does not access
  protected files, request a key, or create an account.
- The [Earthdata Login documentation](https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know)
  requires login for DAAC downloads. Registration was attempted by the human
  on 2026-12-28 and failed at the final step. No successful authenticated
  science-file download was made; do not work around the login.

## What to do next (with a working account and human approval)

Use only the NetCDF version of each orbit. Obtain files from the official
Earthdata distribution, cache and verify them before processing. Restrict to
the desired UTC interval and the repository's KP border. NASA's
[example recipe](https://www.earthdata.nasa.gov/learn/data-recipes/iss-lis-lightning-flash-location-quickview-using-python-2-7-gis)
documents flash-centroid extraction. Confirm V3 variables and time units
against its data guide linked from the catalogue. Convert TAI93 to UTC with
leap-second awareness; do not treat it as ordinary Unix time. Mark each flash
as unknown cloud/ground, leave unsupported current and error fields blank, and
avoid counting the event/group hierarchy in addition to flashes.

An optical flash location is not the precise ground attachment point. Orbit
coverage and detection efficiency vary. Absence of flashes in a cell is not
evidence of no lightning. Document exposure and missing data before any
spatial comparison; the mast positive control may be below optical resolution.

## Other routes checked

| Date | Source | Finding and reason not used |
|---|---|---|
| 2026-12-28 | [KMA North Korean weather observations](https://data.kma.go.kr/data/grnd/selectNkRltmList.do?pgmNo=58) | Synoptic observations from 27 stations, not individual lightning locations. |
| 2026-12-28 | [KMA lightning portal](https://data.kma.go.kr/data/lightning/lightningRltmList.do?pgmNo=641), [network](https://radar.kma.go.kr/eng/notification/lightning/network.do) | Geographic search in Korean worked for 2025-08-01, including a cross-border detection. Preview capped at 10; full download has a separate workflow. [KMA copyright policy](https://data.kma.go.kr/cmmn/static/staticPage.do?page=pageCr) directs users to confirm each work's KOGL label and consult the provider for unlabelled materials. Dataset-specific permission was not confirmed; no detection records reproduced. |
| 2026-12-28 | [FLASHMAP](https://zenodo.org/records/17376946) | Global gridded lightning data with restricted file access. Not downloaded. |
| 2026-12-28 | [WGLC](https://doi.org/10.5281/zenodo.6007052), [paper](https://doi.org/10.5194/essd-13-3219-2021) | Open global detection-efficiency-corrected density climatology; 0.5° and 5 arc-minute products. Valuable fallback, but density is not an individual flash or unadjusted integer stroke count. Do not synthesize a sample of individual strokes from it. |
| 2026-12-28 | [FY-4A LMI](https://data.nsmc.org.cn/dataportal/en/data/dataset.html?dataTypeCode=LMIE&instrumentTypeCode=LMI&satelliteCode=FY4A) | Optical data catalogue has a registration requirement; no new account sought, redistribution permission not established. |
| 2026-12-28 | [NCAR WWLLN RELAMPAGO archive](https://doi.org/10.26023/3ARY-8B4Z-T409) | Global point records, but October 2018–January 2019 is outside the main northern summer season and the data-order/rights route was not established. |
