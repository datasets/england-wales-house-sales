# UK HPI sales source provenance

Retrieved 2026-12-23. Terms were read before CSV download. User agent: `datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

## Source and archive

Publisher: HM Land Registry, UK House Price Index. Release page: https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-october-2026 , published 16 December 2026. Its Sales link targets https://publicdata.landregistry.gov.uk/market-trend-data/house-price-index-data/Sales-2026-10.csv . Archived unchanged as `source.csv`, 5,573,139 bytes, SHA-256 `c9b8d3e19099e08e6f431f5d9b527d0ae13ca3632345e1c173ebe29b5f1ac9ad`. The release page advertises 5.4KB, but the downloaded file is about 5.6MB.

## Inspected coverage

The CSV has headers `Date,Region_Name,Area_Code,Sales_Volume` and 148,668 data rows. All source sales-volume fields are nonempty. For a long national monthly series, select England and Wales `K04000001`: 380 distinct consecutive monthly dates from 1995-01-01 through 2026-08-01; all values are nonnegative integers, none missing. First count: 49,630; final count: 47,161. This is England and Wales, not the whole UK.

The alternative whole-UK series is United Kingdom `K02000001`: 260 distinct consecutive months from 2005-01-01 through 2026-08-01, all integer values with none missing; first 65,834 and last 57,548. Prefer England and Wales for longer history and consistent England/Wales registration geography; choose UK only if its shorter history fits the package scope. Select the provided aggregate directly; do not sum overlapping national/local rows.

## Terms and definitions

Primary terms and methodological guidance: https://www.gov.uk/government/publications/about-the-uk-house-price-index/about-the-uk-house-price-index , section 7 (Republishing data), section 8.6 (Sales volumes table), sections 4.4 and 4.8 (revisions and recent volumes). Section 7 licenses UK HPI data under Open Government Licence v3.0 and requests attribution plus nature and dates of the data. Use the complete publisher-specified attribution in README: Contains HM Land Registry data © Crown copyright and database right 2020. This data is licensed under the Open Government Licence v3.0. Licence: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ . The date 2020 is the attribution year explicitly requested in current guidance, not this archive’s retrieval date.

Sales volumes count transactions included in the electronic register when extracted, assigned to transaction month; they are not final counts of every sale completed that month. The latest two months are omitted. Registrations can arrive later, particularly complex new-build applications; monthly revisions normally cover twelve months and exceptional revisions can extend further. Figures are counts rather than prices, indices, values in pounds or seasonally adjusted volumes. Market-value residential transactions include cash and mortgage purchases; exclusions apply, so this is not interchangeable with HMRC transaction statistics.

## Current processing warning and cross-check

October 2026 official summary: https://www.gov.uk/government/statistics/uk-house-price-index-for-october-2026/uk-house-price-index-summary-october-2026 , section 4. It warns that the latest twelve months are provisional and unsuitable for inferring sales-activity trends. Older-period and new-build registrations remain less complete than historic experience; revisions can be unusually large. In the source file, August 2026 has England 44,740 and Wales 2,421, summing to the England-and-Wales aggregate 47,161; adding Scotland 8,423 and Northern Ireland 1,964 gives the UK aggregate 57,548. The headline October release therefore supplies volumes only through August. Against the September release, ten months from October 2025 to July 2026 were revised, July 2026 most (51,275 to 58,852). Do not interpret the low recent end of the series as a measured collapse in completed sales.

## Source aggregation discrepancy

Full-history cross-check: 379 of 380 England-and-Wales totals equal the separate country counts. January 2025 differs: combined 57,791, England 55,008, Wales 2,777; the combined figure exceeds the sum by six. We preserve the official combined series unchanged. The build pins this exact exception and rejects any new or changed difference. No explanation is inferred.
