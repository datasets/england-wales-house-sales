Home sales in England and Wales fell by two-thirds in a single month, July 2021, as a tax break was cut. Monthly residential property sales recorded in the UK House Price Index for England and Wales, January 1995–August 2026. **Recent counts are incomplete:** HM Land Registry warns against using the latest twelve months to infer sales-activity trends.

## What stands out

Annual sales fell by half in 2008, from about 1.26 million in 2007 to about 640,000, and the 2002 peak of about 1.33 million has not been matched since; the 2021 stamp-duty-holiday spike reached about 1.11 million. Recorded sales ranged from about 25,000 in April 2020 to about 170,000 in June 2021, nearly seven times as many. Those are the lowest and highest monthly counts in this frozen series since 1995. They are unadjusted monthly counts, not seasonally adjusted measures of housing demand.

The chart shows whole years and stops at 2024, because the last twelve months of counts, from September 2025, are incomplete. The CSV retains all published observations. Older periods can also be revised.

## Data

[Download the monthly CSV](https://datahub.io/core/england-wales-house-sales/_r/-/data/monthly.csv).

| Column | Meaning |
| --- | --- |
| `date` | Transaction month, represented by its first day |
| `registered_sales` | Number of residential sales recorded for that transaction month in this release |

There are 380 consecutive months. The extraction selects the source's England and Wales aggregate (`K04000001`) directly. The separate England and Wales counts sum to that aggregate in every month except January 2025, when the official combined count is six sales higher. This extraction retains the published combined count and records the discrepancy rather than silently correcting it. It does not sum overlapping local authorities, regions and nations. The data covers England and Wales, not the whole UK, and includes cash and mortgage transactions that meet UK HPI coverage rules.

## Coverage and revisions

These are counts of transactions included in the electronic register when the source was extracted, rather than final counts of every sale completed in the month. They are assigned to the transaction month, not the date when registration was processed. Commercial transactions, below-market-value sales and some other transfers are excluded; the series is not interchangeable with HMRC property-transaction statistics.

Registration delays affect recent months and particularly new builds. The publisher withholds the two most recent months, so its October 2026 release contains volumes only through August 2026. The [release's sales-volume warning](https://www.gov.uk/government/statistics/uk-house-price-index-for-october-2026/uk-house-price-index-summary-october-2026#sales-volumes) also says older periods and new builds remain less complete than historically and can receive larger revisions. Low recent counts should not be read as a measured collapse in sales.

## Source and licence

Source: HM Land Registry, [UK HPI October 2026 data downloads](https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-october-2026), published 16 December 2026; [Sales CSV](https://publicdata.landregistry.gov.uk/market-trend-data/house-price-index-data/Sales-2026-10.csv). Retrieved 23 December 2026. Definitions, exclusions and republication terms are in [About the UK House Price Index](https://www.gov.uk/government/publications/about-the-uk-house-price-index/about-the-uk-house-price-index).

Contains HM Land Registry data © Crown copyright and database right 2020. This data is licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

The attribution year above is the one requested in the publisher's guidance. This package filters the official CSV to one geography and renames its columns; values are unchanged. No endorsement is implied.

## Upkeep and reproduction

This is a **frozen snapshot** retrieved on 23 December 2026 (the release of 16 December), not an automatically refreshed measure of the current housing market.

The [source repository](https://github.com/datasets/england-wales-house-sales) contains the original CSV, source and licence notes, and a dependency-free Python build:

```sh
python3 build.py
node scripts/validate-datapackage.mjs .
```

The build checks the source checksum, headers, dates, complete monthly sequence and country totals before writing data.
