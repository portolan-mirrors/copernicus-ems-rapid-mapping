# emsr893-natural-land-use: agent guide

EMSR893, Wildfire in Island of Korcula, Croatia (Croatia), activated 2026-07-11. AOIs: 01 Korcula.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR893_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 208
- `product_type`: `GRA` 208
- `notation`: `Not Applicable` 208
- `det_method`: `Automatic extraction` 208
- `damage_gra`: `Affected` 208
- `obj_type`: `3-Forests and Semi-natural Areas` 163; `2-Agricultural Areas` 45
- `info`: `324-Transitional woodland shrub` 132; `312-Coniferous forest` 31; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 27; `221-Vineyards` 18
- `dmg_src_name`: `Legion` 208
- `or_src_name`: `CLC` 208

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr893/emsr893-natural-land-use/emsr893-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR893](../README.md).
- AOI outlines: `aoi_number` joins [emsr893-analysis-extent](../emsr893-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
