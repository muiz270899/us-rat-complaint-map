# Probe notes — additional cities for the rat atlas (round 2, 2026-11-28)

Atlas already has 18 cities: Baltimore, Chicago, New York, Washington DC, Boston, Buffalo,
Detroit, Kansas City, Baton Rouge, Somerville, Pittsburgh, New Orleans, San Francisco,
Cambridge, Cincinnati, Evanston, Hartford, Norfolk.
Already verified-rejected in round 1 (BUILD-REPORT): Seattle, Columbus OH, Austin,
Los Angeles (MyLA311 2023–2025), Nashville, Denver, Minneapolis, Philadelphia (CARTO),
San Antonio, Providence, Honolulu (free-text only), Houston (no 311 dataset on CKAN),
Milwaukee (no 311 dataset on CKAN), Louisville (no usable dataset).
Unverified in round 1 (network/catalog failures, never actually checked): Dallas (only
'Registration' false positives found — re-check), St. Louis, Fort Worth, Tulsa, Birmingham,
Long Beach, San Jose, Oakland, Worcester, Richmond, Phoenix, Salt Lake City,
Raleigh-Durham, Portland OR, Miami, New Haven, Memphis (ArcGIS 499 token), San Diego.

Rule: a city is VERIFIED only with a real API count query under an exact genuine
rat/rodent category + a sample-row check for coordinates.

## Verified candidates (shortlist material)

### Prince George's County, MD — VERIFIED (county, matches rival's 20th jurisdiction)
- Portal/dataset: data.princegeorgescountymd.gov (Socrata) — "County Click 311 - QAlert", id `y8p6-7ur2`. API: https://data.princegeorgescountymd.gov/resource/y8p6-7ur2.json
- Exact categories (field `service_name`): `'Rodents'` = 65 records; `'Infestation of Bugs and/or Rodents'` = 1,114 records — **COMBINED bugs+rodents category, must be labeled combined** (like SF in the atlas). Total 1,179 pulled (= rival's PG count exactly: 1,114 + 65).
- Coordinates: YES, per-record latitude/longitude. With coords: 'Rodents' 56/65; combined 981/1,114 → **1,037 mapped of 1,179 pulled**.
- Dates: combined 2012-07-12 → 2016-07-21; 'Rodents' 2012-08-31 → 2016-08-13. **DEAD SERIES** — the QAlert system ended 2016; the successor datasets (Motorola `8nyi-qgn7`, 2016→2026, and `2ywx-ipcd`, 2021→2026) have NO rodent category (only Registration/Alteration false positives). Label honestly as a 2012–2016 historical series.
- Traps: combined category dominates (94% of the count is bugs-and/or-rodents, not rodents-only). No duplicates seen; dedupe on service_request_id if integrated.

## Rejections / dead ends (one line each)

- Oakland, CA — REJECTED (verified): OAK 311 dataset `quth-gb8e` on data.oaklandca.gov has only 35 coarse reqcategory codes (ILLDUMP, ABANDONED AUTO, OTHER, …), no rat/rodent category; the Call Center dataset also publishes no coordinate columns.
- Prince George's County successor systems — REJECTED: Motorola `8nyi-qgn7` (2016–2026) and `2ywx-ipcd` (2021–2026) contain no rodent category (only Registration/Alteration/Operation false positives).
- Gainesville, FL — REJECTED (verified): myGNV 311 (`78uv-94ar`) request_type matches for RAT/RODENT are only substring traps ('Vehicle (Abandoned/Non-Operational)', 'Unincorporated'); rodent mentions exist only in free-text descriptions. No genuine category.
- Miami-Dade County, FL — REJECTED (verified): yearly 311 tables on ArcGIS (services.arcgis.com/8Pc9XBTAsYuxx9Ny, data_311_2017…2023) have lat/lon but `issue_type` contains NO rodent category — only substring traps (REFRIGERATOR, INOPERATIVE) and animal-services catch-alls (ANIMAL BITE, DEAD ANIMAL PICKUP, ANIMAL CRUELTY).
- Montgomery County, MD — REJECTED: domain catalog (data.montgomerycountymd.gov) contains no 311 service-request dataset (q='311' returns only noise/housing/tax datasets).
- Dallas, TX — UNVERIFIED/BLOCKED: data.dallastexas.gov disconnects every API path from this network (catalog + dataset metadata, repeated attempts); the rival's 1,266 Dallas records (ending 2019-12-15) could not be confirmed with a count query here, so Dallas cannot be shortlisted under the strict rule.
- Rochester, NY — REJECTED (verified): 311_Case_Data FeatureServer (51,721 cases) has ZERO rat/rodent values in Subject/Reason/Type and publishes no coordinate fields.
- City of Miami, FL — UNVERIFIED/BLOCKED: a Socrata dataset exists ("City of Miami Service Requests (Beta)", `6q9s-asrs`) but data.miamigov.com disconnects on every API call from this network; no count query possible.
- Tulsa OK, Omaha NE, Worcester MA, Atlanta GA, Jacksonville FL, Toledo OH — UNVERIFIED/BLOCKED: portal/API endpoints disconnect from this network (same class as Dallas).
- No usable 311 dataset found (catalog/Hub searches empty or portal not API-queryable): Fort Worth, San Jose, Sacramento, New Haven, Alexandria VA, Las Vegas, Birmingham AL, Syracuse NY (Hub: 0 results for '311'), Long Beach, El Paso, Colorado Springs, Madison WI, St. Louis, Salt Lake City, Richmond VA (Socrata domain holds only community surveys), Des Moines (Hub: 0), Greensboro NC (Hub: 0), Durham NC, Grand Rapids MI, Phoenix AZ, Cleveland OH (CKAN 404), Lexington KY, Albany NY, St. Paul MN (CKAN 404), Virginia Beach VA, Charlotte NC (Hub: 0), Raleigh NC (Hub: 0), Tampa FL (Hub 404), Orlando FL (Hub 404).

## Round-2 bottom line

Only ONE new jurisdiction verified: Prince George's County, MD (+1,179 pulled / +1,037
with coordinates, 2012–2016 dead series, 94% of it a combined bugs-and/or-rodents
category that must be labeled combined; rodents-only purity cut = 65 pulled / 56 mapped).
Atlas would go 18 → 19 jurisdictions. No other US city with a genuine, separable,
coordinate-bearing rat/rodent 311 category could be verified from official APIs —
consistent with round 1's conclusion that the atlas is near the honest maximum.
The one known-real dataset left unverified is Dallas (network-blocked here).
