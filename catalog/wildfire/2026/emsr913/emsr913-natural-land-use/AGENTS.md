# emsr913-natural-land-use: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 9,952
- `product_type`: `GRA` 9,952
- `notation`: `Not Applicable` 9,952
- `det_method`: `Automatic extraction` 9,952
- `damage_gra`: `Affected` 9,952
- `obj_type`: `3-Forests and Semi-natural Areas` 9,329; `2-Agricultural Areas` 379; `998-Other` 244
- `info`: `324-Transitional woodland shrub` 3,962; `311-Broad-leaved forest` 2,545; `312-Coniferous forest` 1,441; `323-Sclerophyllous vegetation` 692; `313-Mixed forest` 539; `998-Other` 244; `244-Agro-forestry areas` 177; `321-Natural grassland` 120; `212-Permanently irrigated land` 86; `223-Olive groves` 78; `333-Sparsely vegetated areas` 30; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 17; `231-Pastures` 14; `222-Fruit trees and berry plantations` 5; `211-Non-irrigated arable land` 2
- `dmg_src_name`: `WorldView-3` 9,952
- `or_src_name`: `CLC` 9,952

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-natural-land-use/emsr913-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- AOI outlines: `aoi_number` joins [emsr913-analysis-extent](../emsr913-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
