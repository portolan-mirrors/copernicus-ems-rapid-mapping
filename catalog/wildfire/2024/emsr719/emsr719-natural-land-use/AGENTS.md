# emsr719-natural-land-use: agent guide

EMSR719, Wildfire in Tàrbena, Alicante, Spain (Spain), activated 2024-04-16. AOIs: 01 Tàrbena.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR719_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 70
- `product_type`: `GRA` 70
- `notation`: `Not Applicable` 70
- `det_method`: `Automatic extraction` 70
- `damage_gra`: `Affected` 70
- `obj_type`: `3-Forests and Semi-natural Areas` 48; `2-Agricultural Areas` 22
- `info`: `332-Bare rock` 16; `223-Olive groves` 12; `312-Coniferous forest` 10; `242-Complex cultivation patterns` 10; `323-Sclerophyllous vegetation` 8; `321-Natural grassland` 7; `324-Transitional woodland shrub` 7
- `dmg_src_name`: `Pleiades-1A-1B` 70
- `or_src_name`: `CLC` 70

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr719/emsr719-natural-land-use/emsr719-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR719](../README.md).
- AOI outlines: `aoi_number` joins [emsr719-analysis-extent](../emsr719-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
