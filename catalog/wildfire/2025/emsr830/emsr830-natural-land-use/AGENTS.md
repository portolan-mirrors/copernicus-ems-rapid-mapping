# emsr830-natural-land-use: agent guide

EMSR830, Wildfire in Campania, Italy (Italy), activated 2025-08-09. AOIs: 01 Terzigno.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR830_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 115
- `product_type`: `GRA` 115
- `notation`: `Not Applicable` 115
- `det_method`: `Automatic extraction` 115
- `damage_gra`: `Affected` 115
- `obj_type`: `3-Forests and Semi-natural Areas` 101; `2-Agricultural Areas` 14
- `info`: `334-Burnt areas` 41; `324-Transitional woodland shrub` 29; `313-Mixed forest` 12; `332-Bare rock` 8; `311-Broad-leaved forest` 8; `222-Fruit trees and berry plantations` 7; `242-Complex cultivation patterns` 7; `333-Sparsely vegetated areas` 3
- `dmg_src_name`: `WorldView-3` 115
- `or_src_name`: `CLC` 115

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-natural-land-use/emsr830-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR830](../README.md).
- AOI outlines: `aoi_number` joins [emsr830-analysis-extent](../emsr830-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
