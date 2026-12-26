# emsr679-natural-land-use: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 269
- `product_type`: `GRA` 269
- `notation`: `Not Applicable` 269
- `det_method`: `Automatic extraction` 269
- `damage_gra`: `Affected` 269
- `obj_type`: `2-Agricultural Areas` 134; `3-Forests and Semi-natural Areas` 107; `998-Other` 28
- `info`: `323-Sclerophyllous vegetation` 74; `242-Complex cultivation patterns` 45; `321-Natural grassland` 32; `211-Non-irrigated arable land` 31; `998-Other` 28; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 18; `222-Fruit trees and berry plantations` 15; `223-Olive groves` 13; `212-Permanently irrigated land` 10; `231-Pastures` 2; `312-Coniferous forest` 1
- `dmg_src_name`: `GeoEye-1` 269
- `or_src_name`: `CLC` 269

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-natural-land-use/emsr679-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- AOI outlines: `aoi_number` joins [emsr679-analysis-extent](../emsr679-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
