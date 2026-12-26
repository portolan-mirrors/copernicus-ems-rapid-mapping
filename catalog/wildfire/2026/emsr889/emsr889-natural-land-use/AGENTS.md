# emsr889-natural-land-use: agent guide

EMSR889, Wildfire in Pyrenees Regional Park, France (France), activated 2026-07-07. AOIs: 01 Trevillach.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR889_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,871
- `product_type`: `GRA` 1,871
- `notation`: `Not Applicable` 1,871
- `det_method`: `Automatic extraction` 1,871
- `damage_gra`: `Affected` 1,871
- `obj_type`: `2-Agricultural Areas` 1,023; `3-Forests and Semi-natural Areas` 768; `998-Other` 80
- `info`: `323-Sclerophyllous vegetation` 485; `242-Complex cultivation patterns` 428; `222-Fruit trees and berry plantations` 228; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 211; `311-Broad-leaved forest` 192; `221-Vineyards` 156; `324-Transitional woodland shrub` 91; `998-Other` 80
- `dmg_src_name`: `Legion` 1,871
- `or_src_name`: `CLC` 1,871

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-natural-land-use/emsr889-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR889](../README.md).
- AOI outlines: `aoi_number` joins [emsr889-analysis-extent](../emsr889-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
