# emsr925-natural-land-use: agent guide

EMSR925, Wildfire in Segorbe, Spain (Spain), activated 2026-08-21. AOIs: 01 Gátova.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR925_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 105
- `product_type`: `GRA` 105
- `notation`: `Not Applicable` 105
- `det_method`: `Automatic extraction` 105
- `damage_gra`: `Affected` 105
- `obj_type`: `2-Agricultural Areas` 84; `3-Forests and Semi-natural Areas` 21
- `info`: `223-Olive groves` 64; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 17; `321-Natural grassland` 13; `222-Fruit trees and berry plantations` 3; `323-Sclerophyllous vegetation` 3; `334-Burnt areas` 3; `312-Coniferous forest` 2
- `dmg_src_name`: `GeoSat-2` 105
- `or_src_name`: `CLC` 105

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-natural-land-use/emsr925-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR925](../README.md).
- AOI outlines: `aoi_number` joins [emsr925-analysis-extent](../emsr925-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
