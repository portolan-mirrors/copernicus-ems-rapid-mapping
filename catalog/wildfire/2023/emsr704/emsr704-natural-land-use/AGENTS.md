# emsr704-natural-land-use: agent guide

EMSR704, Wildfire in Valencia region, Spain (Spain), activated 2023-11-02. AOIs: 01 Villalonga.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR704_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 240
- `product_type`: `GRA` 240
- `notation`: `Not Applicable` 240
- `det_method`: `Automatic extraction` 240
- `damage_gra`: `Affected` 240
- `obj_type`: `2-Agricultural Areas` 121; `3-Forests and Semi-natural Areas` 105; `998-Other` 14
- `info`: `222-Fruit trees and berry plantations` 119; `321-Natural grassland` 41; `323-Sclerophyllous vegetation` 40; `312-Coniferous forest` 23; `998-Other` 14; `242-Complex cultivation patterns` 1; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 1; `324-Transitional woodland shrub` 1
- `dmg_src_name`: `SkySat` 185; `PlanetScope` 55
- `or_src_name`: `CLC` 240

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-natural-land-use/emsr704-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR704](../README.md).
- AOI outlines: `aoi_number` joins [emsr704-analysis-extent](../emsr704-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
