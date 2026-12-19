# Probe round 2 (independent re-probe, 2026-11-28) — more cities for the rat atlas

Method: Socrata catalog API + per-domain data.json catalogs, ArcGIS Hub/sharing
search, and **direct API verification** (exact-match count queries, coordinate
counts, date-range stats, sample rows) on every shortlisted portal. A city is
VERIFIED only with a genuine rodent category value in a controlled category
field + native coordinates. Free-text-only mentions and substring traps
(opeRATions, RegistRATion, GRATE, RATE, Horatio St…) never count.

Atlas baseline: 18 cities. Prince George's County, MD was verified separately
(see probe-notes.md: +1,179 pulled / +1,037 mapped, 2012–2016 dead series,
94% combined category).

---

## VERIFIED ADDABLE

### 1. Denver, CO — VERIFIED ✔ (largest find of this round)

- **Portal**: City & County of Denver open data (ArcGIS, org
  `The_City_and_County_of_Denver`). Two source families, same schema
  (fields: `Case_Summary` = category, `Case_Created_Date`, `Latitude`,
  `Longitude`, `Agency`, `Division`, `Neighborhood`):
  - Yearly archive tables `311_Service_Requests_<year>` (FeatureServer table 0),
    2007–2023: https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/311_Service_Requests_2023/FeatureServer
  - Current rolling-12-months table `ODC_service_requests_311` (table 53):
    https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/ODC_service_requests_311/FeatureServer/53
- **Exact rodent categories** (field `Case_Summary`; taxonomy label changed
  over the years — all values below verified by exact-match count queries):
  - `'Rat Problems'` 2007–2015: **293** pulled, 270 with coordinates
    (per year: 2007:19, 2008:19, 2009:15, 2010:25, 2011:29, 2012:51, 2013:31, 2014:38, 2015:66)
  - `'Mice Problems'` 2007: **1** (1 with coordinates)
  - `'EQ - Rats'` 2016–2019: **184**, all with coordinates
    (2016:1, 2017:47, 2018:90, 2019:46 — EQ = Environmental Quality, Denver Public Health)
  - `'Rats'` 2020: **139**, 2021: **158**, 2022: **91**, 2023: **79** — all with coordinates
  - `'Rats & Mice'` 2022: **119**, 2023: **133** — all with coordinates
  - Rolling table (2025-11-25 → 2026-11-19): `'Rats'` **91** (86 with coords),
    `'Rats & Mice'` **135** (110 with coords)
  - **Rodent-pure total: 1,423 pulled / 1,370 with native coordinates.**
- **Combined category (optional, must be labeled combined)**:
  `'Cockroaches, rodents, maggots, ants, spiders, fleas'` (2015 only):
  **394** pulled, all with coordinates (2015-02-09 → 2015-11-13).
  With it: 1,817 pulled / 1,764 mapped.
- **Date range**: 2007-03-15 → 2026-11-19 overall. **Gap**: Jan 2024 –
  Nov 24, 2025 is not covered — the AGOL "2024" item exposes no queryable
  service URL and the current table is a rolling 12 months. Label honestly.
- **Nature**: resident-filed 311 cases (Denver 311 / pocketgov intake;
  `Case_Source` field present). Rat topics route to Public Health &
  Environment / Animal Protection. **Not** proactive baiting/inspection logs.
- **Dedupe**: no case-number field is published; use each table's
  OBJECTID/ObjectId (year-partitioned static snapshots, so keys are stable
  per table and years cannot overlap).
- **Caveat**: in the yearly archives `Case_Summary` also contains free-text
  one-offs (agent-typed summaries, e-mail subjects). Only the exact controlled
  values above are counted — the same standard that rejected Louisville's
  free-text-only rodent mentions. `'Food Safety/Mice'` (2 records, rolling
  table) is a separate food-safety topic, not counted.

### 2. Berkeley, CA — VERIFIED ✔ (marginal: tiny, combined category)

- **Portal/dataset**: data.cityofberkeley.info (Socrata) — "311 Cases",
  id `p88g-6gs2`. API: https://data.cityofberkeley.info/resource/p88g-6gs2.json
- **Category** (field `case_request`): `'Vector Control'` — Berkeley
  Environmental Health's vector program (rats/mice, mosquitoes and other
  vectors). **Combined category — must be labeled combined**, like SF in the
  atlas; the rodent share cannot be separated from the data.
- **Counts**: **25 pulled / 25 with native coordinates** (fields
  `latitude`/`longitude` on every record).
- **Dates**: 2026-01-24 → 2026-06-24. The dataset spans 2018–2026
  (20,999 cases) but the `Vector Control` value only appears from 2026 —
  a newly introduced category; earlier vector complaints were logged under
  other values and cannot be recovered as a category.
- **Nature**: resident-filed 311 cases. Dedupe on `case_id`.
- Verdict: genuine and addable, but only +25 records and a combined label.

---

## REJECTIONS — probed this round, with the actual API evidence

### Task-list portals

- **St. Louis, MO** — REJECTED: no 311/CSB service-request dataset found in
  Socrata catalog, ArcGIS sharing, or Hub v3 search (only county GIS layers
  and unrelated items). Not API-queryable.
- **Memphis, TN** — REJECTED: data.memphistn.gov is an ArcGIS Hub; its
  data.json catalog contains **no** 311/service-request dataset at all
  (only metrics dashboards). Socrata catalog: "Domain not found".
- **Louisville, KY** — REJECTED (verified): official yearly FeatureServers
  (services1.arcgis.com/79kfd2K6fskCAkyg, `metro_311_2025` etc.) have
  lat/lon + `service_name`, but `service_name` has **zero** rodent/rat
  values; rodents appear only in the free-text `description` field
  (overgrown-lot complaints). No genuine category.
- **Columbus, OH** — REJECTED: only a web map app (gis.columbus.gov/coc311map)
  is published; no queryable 311 dataset in Hub/sharing catalogs.
- **Charlotte, NC** — REJECTED (verified): official layer
  gis.charlottenc.gov `ODP/ServiceRequests311` has REQUEST_TYPE +
  LATITUDE/LONGITUDE + REQUEST_NO, but REQUEST_TYPE matches for RAT/RODENT
  are only traps ('CDOT GRATE DAMAGE/REPLACE', 'UT RATE CHANGE'). No rodent category.
- **San Antonio, TX** — REJECTED (verified): `311_All_Service_Calls`
  (services.arcgis.com/g1fRTDLeMgspWrYp) — Category/ReasonName/TypeName have
  no rodent value; %RAT% hits are 'Field Operations', 'Traffic Operations',
  'Registration Required' and street names. (Has XCOORD/YCOORD, but nothing to map.)
- **Philadelphia, PA** — REJECTED (verified by CARTO SQL): phl.carto.com
  `public_cases_fc` — zero service_name values matching rodent/rat/pest/
  vector/mice; the only animal value is 'Dead Animal in Street' (11,302).
  Philly 311 genuinely has no rodent category.
- **Austin, TX** — REJECTED (verified): the unified Austin 311 dataset is
  retired; data.austintexas.gov / datahub.austintexas.gov now publish only
  department slices. The Transportation & Public Works slice (`38mr-dwji`)
  has zero rodent/rat values in `sr_description`.
- **Minneapolis, MN** — REJECTED (verified): official yearly services
  `Public_311_2015…2026` (services.arcgis.com/afSMGVsC7QlRK1kZ). RODENT
  count = **0** in SUBJECTNAME/REASONNAME/TYPENAME/TITLE for 2015, 2020 and
  2025 (full group-by on 2025: only 'City Administration' and 'Pollution
  Control Annual Registration' traps).
- **Seattle, WA** — REJECTED (verified): the published "Customer Service
  Requests" dataset (data.seattle.gov `5ngg-rpne`) has **no category/type
  column at all** — only department, dates, status and coordinates. Rodent
  requests cannot be separated.
- **Portland, OR** — REJECTED: no Socrata domain ("Domain not found"),
  data.json empty, no 311 request dataset in Hub/sharing. PDX 311 does not
  publish request-level open data.
- **Cleveland, OH** — REJECTED (verified): opendataCLE `Data_311`
  (services3.arcgis.com/dty2kHktVXHrqO8i) has service_name + lat/long, but
  the only %RAT% values are 'Rental Registration…' traps; no rodent category.
- **Milwaukee, WI** — REJECTED (verified): CKAN "Call Center Data" is the
  only 311-like dataset; its datastore is empty (total 0) and the CSV
  schema is CREATIONDATE, OBJECTDESC (address), TITLE, CLOSEDDATETIME,
  CASECLOSUREREASONDESCRIPTION — **no coordinate columns at all**.
- **Nashville, TN** — REJECTED (verified): hubNashville 2017–present
  (services2.arcgis.com/HdTo6HJqh92wn4D8) has Latitude/Longitude, but
  Request_Type/Subrequest_Type matches are only traps ('Operating Budget',
  'Voter Registration', 'Storm Grate', 'Integration Issue'). No rodent category.
- **Houston, TX** — REJECTED (verified): official layer
  mycity2.houstontx.gov `HOUSTON311_RECENT_SR_SNOW` has LATITUDE/LONGITUDE,
  but CASE_TYPE has no rodent value (only 'Restoration Due to Utility Work'
  trap). CKAN data.houstontx.gov holds no 311 dataset (only a Lagan
  knowledge dump and BARC shelter data — not 311 complaints).
- **Virginia Beach, VA** — REJECTED: data.vbgov.com API does not respond
  with data; no 311 dataset in Hub/sharing catalogs.

### Additional portals probed this round

- **Sacramento, CA** — REJECTED (verified): `SalesForce311_View`
  (services5.arcgis.com/54falWtcpty3V47Z) — CategoryName matches are only
  '…Government Operations and Transportation' / 'Administrative' traps, and
  the view publishes **no coordinate fields** (ZIP/neighborhood only).
- **Lexington, KY** — REJECTED (verified): LexCall `CitizenRequests_public`
  (services1.arcgis.com/Mg7DLdfYcSWIaDnu) has lat/lon fields, but
  Problem_Code__c has no rodent value; Problem_text__c matches are
  'Infiltration'/'Grate' traps.
- **City of Miami, FL** — REJECTED (verified): `City_of_Miami_311_Service_Requests_Since_2015`
  (services1.arcgis.com/CvuPhqcTQpZPT9qY) — full distinct issue_Description
  scan: only 'DEAD ANIMAL PICKUP', 'POULTRY (CHICKEN) OR GRAZING ANIMAL',
  'TREE PEST CONTROL'. No rodent category. (Separate jurisdiction from
  Miami-Dade County, rejected in round 1.)
- **Tacoma, WA** — REJECTED (verified): city-published SeeClickFix mirror
  (services3.arcgis.com/SCwJH1pD8WSn5T5y) — category matches are only
  '…Alterations' / 'Business Operating…' traps; no rodent category.
- **Elgin, IL** — REJECTED (verified): `Requests_311_View_Layer` —
  requestType clean of rodent; subject matches are 'Restoration/Registration'
  traps; layer has no coordinate fields (location is a text string).
- **Scranton, PA** — REJECTED (verified): `311_Requests_public` —
  reqcategory/reqtype clean; only 'Horatio Ave' street-name traps; no
  coordinate fields.
- **Aurora, CO** — REJECTED: the "311 Service Requests view" item's service
  URL returns "Invalid URL"; not queryable.
- **Montgomery, AL** — REJECTED: the "Received 311 Service Requests" item's
  service path 404s on gis.montgomeryal.gov; not queryable.
- **Indianapolis, IN / Winston-Salem, NC / Spokane, WA / Salt Lake City, UT /
  Lincoln, NE / Fort Wayne, IN / Tallahassee, FL / Huntsville, AL /
  Little Rock, AR / El Paso, TX / Bellevue, WA / Pasadena, CA /
  Jersey City, NJ / Kansas City, KS / Worcester, MA / Richmond, VA /
  Durham, NC / Savannah, GA / Albuquerque, NM / Tempe, AZ** — REJECTED:
  no official 311 service-request dataset found in ArcGIS Hub/sharing or
  Socrata/CKAN catalogs (Tempe publishes only 311 performance summaries,
  not request-level data). Richmond's Socrata domain holds only community
  surveys (re-confirmed).
- **Baltimore County, MD** — UNVERIFIED/BLOCKED: data.baltimorecountymd.gov
  connections fail from this network (HTTP 000, same class as Dallas).
- **South Bend, IN** — UNVERIFIED/BLOCKED: data.southbendin.gov connections
  fail from this network (HTTP 000). A Socrata 311 dataset is believed to
  exist there but could not be count-verified, so it cannot be shortlisted.
- **Howard County, MD** — REJECTED: data.howardcountymd.gov is not an
  open-data API host (IIS 404); no Tell HoCo dataset found in catalogs.

---

## Round-2 bottom line

Two new verified jurisdictions:

| # | Jurisdiction | Pulled | With coordinates | Series |
|---|---|---:|---:|---|
| 1 | Denver, CO | 1,423 (+394 combined optional) | 1,370 (+394) | 2007–2023 + rolling 2025-11→2026-11 (2024 gap) |
| 2 | Berkeley, CA | 25 | 25 | 2026 only, combined 'Vector Control' |

Combined with Prince George's County, MD (verified separately:
1,179 / 1,037, 2012–2016 dead series, combined-heavy), the atlas can go
**18 → 21 jurisdictions**. Every other plausible US portal was either
verified to have no rodent category, no category field, no coordinates,
or no queryable dataset — the honest maximum is close.
