# emsr899-natural-land-use: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 88,022
- `product_type`: `GRA` 88,022
- `notation`: `Not Applicable` 88,022
- `det_method`: `Automatic extraction` 88,022
- `damage_gra`: `Affected` 88,022
- `obj_type`: `3-Forests and Semi-natural Areas` 81,778; `2-Agricultural Areas` 3,615; `998-Other` 2,404; `4-Wetlands` 225
- `info`: `312-Coniferous forest` 56,170; `324-Transitional woodland shrub` 22,735; `998-Other` 2,404; `313-Mixed forest` 1,864; `211-Non-irrigated arable land` 1,771; `242-Complex cultivation patterns` 1,647; `311-Broad-leaved forest` 514; `322-Moors and heathland` 311; `331-Beaches, dunes, and sand plains` 184; `222-Fruit trees and berry plantations` 157; `411-Inland marshes` 141; `421-Salt marshes` 84; `231-Pastures` 40
- `dmg_src_name`: `Legion` 88,022
- `or_src_name`: `CLC` 88,022

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-natural-land-use/emsr899-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- AOI outlines: `aoi_number` joins [emsr899-analysis-extent](../emsr899-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
