# emsr896-natural-land-use: agent guide

EMSR896, Wildfire in Aragon, Spain (Spain), activated 2026-07-16. AOIs: 01 Asin.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR896_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 8,668
- `product_type`: `GRA` 8,668
- `notation`: `Not Applicable` 8,668
- `det_method`: `Automatic extraction` 8,668
- `damage_gra`: `Affected` 8,668
- `obj_type`: `2-Agricultural Areas` 5,437; `3-Forests and Semi-natural Areas` 3,202; `998-Other` 29
- `info`: `211-Non-irrigated arable land` 3,147; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 2,129; `323-Sclerophyllous vegetation` 1,371; `324-Transitional woodland shrub` 651; `313-Mixed forest` 534; `311-Broad-leaved forest` 262; `321-Natural grassland` 246; `242-Complex cultivation patterns` 134; `312-Coniferous forest` 99; `331-Beaches, dunes, and sand plains` 35; `998-Other` 29; `212-Permanently irrigated land` 21; `222-Fruit trees and berry plantations` 6; `333-Sparsely vegetated areas` 4
- `dmg_src_name`: `SPOT-6-7` 8,668
- `or_src_name`: `CLC` 8,668

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-natural-land-use/emsr896-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR896](../README.md).
- AOI outlines: `aoi_number` joins [emsr896-analysis-extent](../emsr896-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
