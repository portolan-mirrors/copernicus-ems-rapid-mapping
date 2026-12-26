# emsr905-natural-land-use: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,199
- `product_type`: `GRA` 2,199
- `notation`: `Not Applicable` 2,199
- `det_method`: `Automatic extraction` 2,199
- `damage_gra`: `Affected` 2,199
- `obj_type`: `3-Forests and Semi-natural Areas` 1,209; `2-Agricultural Areas` 920; `998-Other` 70
- `info`: `222-Fruit trees and berry plantations` 718; `312-Coniferous forest` 508; `323-Sclerophyllous vegetation` 317; `311-Broad-leaved forest` 179; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 113; `324-Transitional woodland shrub` 109; `321-Natural grassland` 72; `998-Other` 70; `223-Olive groves` 36; `212-Permanently irrigated land` 27; `242-Complex cultivation patterns` 26; `334-Burnt areas` 14; `313-Mixed forest` 10
- `dmg_src_name`: `Legion` 2,199
- `or_src_name`: `CLC` 2,199

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-natural-land-use/emsr905-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- AOI outlines: `aoi_number` joins [emsr905-analysis-extent](../emsr905-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
