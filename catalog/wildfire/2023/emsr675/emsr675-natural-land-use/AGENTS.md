# emsr675-natural-land-use: agent guide

EMSR675, Wildfire on Rhodes island, Greece (Greece), activated 2023-07-19. AOIs: 01 Salakos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR675_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 695
- `product_type`: `GRA` 695
- `notation`: `Not Applicable` 695
- `det_method`: `Automatic extraction` 695
- `damage_gra`: `Affected` 695
- `obj_type`: `2-Agricultural Areas` 378; `3-Forests and Semi-natural Areas` 249; `998-Other` 68
- `info`: `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 170; `223-Olive groves` 161; `323-Sclerophyllous vegetation` 91; `998-Other` 68; `331-Beaches, dunes, and sand plains` 56; `324-Transitional woodland shrub` 45; `242-Complex cultivation patterns` 38; `321-Natural grassland` 33; `312-Coniferous forest` 24; `211-Non-irrigated arable land` 7; `222-Fruit trees and berry plantations` 2
- `dmg_src_name`: `GeoEye-1` 695
- `or_src_name`: `CLC` 695

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-natural-land-use/emsr675-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR675](../README.md).
- AOI outlines: `aoi_number` joins [emsr675-analysis-extent](../emsr675-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
