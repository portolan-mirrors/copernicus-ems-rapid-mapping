# emsr881-natural-land-use: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,891
- `product_type`: `GRA` 2,891
- `notation`: `Not Applicable` 2,891
- `det_method`: `Automatic extraction` 2,891
- `damage_gra`: `Affected` 2,891
- `obj_type`: `3-Forests and Semi-natural Areas` 1,407; `2-Agricultural Areas` 1,273; `998-Other` 211
- `info`: `244-Agro-forestry areas` 727; `324-Transitional woodland shrub` 718; `323-Sclerophyllous vegetation` 387; `998-Other` 211; `231-Pastures` 200; `311-Broad-leaved forest` 167; `222-Fruit trees and berry plantations` 154; `223-Olive groves` 122; `331-Beaches, dunes, and sand plains` 57; `321-Natural grassland` 41; `333-Sparsely vegetated areas` 37; `211-Non-irrigated arable land` 34; `212-Permanently irrigated land` 33; `242-Complex cultivation patterns` 3
- `dmg_src_name`: `Legion` 2,891
- `or_src_name`: `CLC` 2,891

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-natural-land-use/emsr881-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- AOI outlines: `aoi_number` joins [emsr881-analysis-extent](../emsr881-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
