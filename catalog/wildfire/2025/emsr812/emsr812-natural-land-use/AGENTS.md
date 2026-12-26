# emsr812-natural-land-use: agent guide

EMSR812, Wildfire in Pauls, Spain (Spain), activated 2025-07-08. AOIs: 01 Pauls.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR812_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,441
- `product_type`: `GRA` 2,441
- `notation`: `Not Applicable` 2,441
- `det_method`: `Automatic extraction` 2,441
- `damage_gra`: `Affected` 2,441
- `obj_type`: `2-Agricultural Areas` 1,594; `3-Forests and Semi-natural Areas` 844; `998-Other` 3
- `info`: `223-Olive groves` 1,192; `323-Sclerophyllous vegetation` 410; `312-Coniferous forest` 291; `222-Fruit trees and berry plantations` 204; `242-Complex cultivation patterns` 198; `333-Sparsely vegetated areas` 67; `324-Transitional woodland shrub` 42; `313-Mixed forest` 34; `998-Other` 3
- `dmg_src_name`: `Pleiades-1A-1B` 2,441
- `or_src_name`: `CLC` 2,441

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr812/emsr812-natural-land-use/emsr812-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR812](../README.md).
- AOI outlines: `aoi_number` joins [emsr812-analysis-extent](../emsr812-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
