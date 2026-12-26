# emsr731-natural-land-use: agent guide

EMSR731, Wildfire in Alpochori, Greece (Greece), activated 2024-06-23. AOIs: 01 Alpochori.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR731_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 66
- `product_type`: `GRA` 66
- `notation`: `Not Applicable` 66
- `det_method`: `Automatic extraction` 66
- `damage_gra`: `Affected` 66
- `obj_type`: `2-Agricultural Areas` 45; `998-Other` 21
- `info`: `223-Olive groves` 27; `998-Other` 21; `242-Complex cultivation patterns` 10; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 7; `222-Fruit trees and berry plantations` 1
- `dmg_src_name`: `WorldView-2` 66
- `or_src_name`: `CLC` 66

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr731/emsr731-natural-land-use/emsr731-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR731](../README.md).
- AOI outlines: `aoi_number` joins [emsr731-analysis-extent](../emsr731-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
