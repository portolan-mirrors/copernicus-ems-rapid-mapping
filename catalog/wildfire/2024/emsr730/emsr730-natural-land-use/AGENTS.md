# emsr730-natural-land-use: agent guide

EMSR730, Wildfire in Latas, Greece (Greece), activated 2024-06-22. AOIs: 01 Latas.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR730_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 256
- `product_type`: `GRA` 256
- `notation`: `Not Applicable` 256
- `det_method`: `Automatic extraction` 256
- `damage_gra`: `Affected` 256
- `obj_type`: `2-Agricultural Areas` 201; `3-Forests and Semi-natural Areas` 55
- `info`: `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 95; `211-Non-irrigated arable land` 55; `242-Complex cultivation patterns` 49; `323-Sclerophyllous vegetation` 31; `324-Transitional woodland shrub` 21; `312-Coniferous forest` 3; `223-Olive groves` 2
- `dmg_src_name`: `Pleiades-1A-1B` 256
- `or_src_name`: `CLC` 256

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr730/emsr730-natural-land-use/emsr730-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR730](../README.md).
- AOI outlines: `aoi_number` joins [emsr730-analysis-extent](../emsr730-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
