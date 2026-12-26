# emsr674-natural-land-use: agent guide

EMSR674, Wildfire in Eastern Peloponnese Region, Greece (Greece), activated 2023-07-18. AOIs: 01 Isthmia.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR674_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 117
- `product_type`: `GRA` 117
- `notation`: `Not Applicable` 117
- `det_method`: `Automatic extraction` 117
- `damage_gra`: `Affected` 117
- `obj_type`: `2-Agricultural Areas` 64; `3-Forests and Semi-natural Areas` 28; `998-Other` 25
- `info`: `242-Complex cultivation patterns` 43; `998-Other` 25; `323-Sclerophyllous vegetation` 18; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 17; `324-Transitional woodland shrub` 5; `312-Coniferous forest` 5; `223-Olive groves` 4
- `dmg_src_name`: `Pleiades-1A-1B` 117
- `or_src_name`: `CLC` 117

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-natural-land-use/emsr674-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR674](../README.md).
- AOI outlines: `aoi_number` joins [emsr674-analysis-extent](../emsr674-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
