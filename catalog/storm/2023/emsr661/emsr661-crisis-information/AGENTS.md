# emsr661-crisis-information: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 06 Mrauk.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `GRA` 1
- `obj_desc`: `Temporary camp` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Camp` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Pleiades-1A-1B` 1

`obj_desc` = `Temporary camp` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-crisis-information/emsr661-crisis-information.parquet')
WHERE "obj_desc" = 'Temporary camp'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- AOI outlines: `aoi_number` joins [emsr661-analysis-extent](../emsr661-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
