# emsr677-natural-land-use: agent guide

EMSR677, Wildfire in Corfu, Greece (Greece), activated 2023-07-24. AOIs: 01 Kerkira.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR677_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 137
- `product_type`: `GRA` 137
- `notation`: `Not Applicable` 137
- `det_method`: `Automatic extraction` 137
- `damage_gra`: `Affected` 137
- `obj_type`: `3-Forests and Semi-natural Areas` 88; `2-Agricultural Areas` 44; `998-Other` 5
- `info`: `323-Sclerophyllous vegetation` 61; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 31; `321-Natural grassland` 13; `242-Complex cultivation patterns` 11; `333-Sparsely vegetated areas` 11; `998-Other` 5; `313-Mixed forest` 3; `223-Olive groves` 2
- `dmg_src_name`: `Pleiades-1A-1B` 137
- `or_src_name`: `CLC` 137

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-natural-land-use/emsr677-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR677](../README.md).
- AOI outlines: `aoi_number` joins [emsr677-analysis-extent](../emsr677-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
