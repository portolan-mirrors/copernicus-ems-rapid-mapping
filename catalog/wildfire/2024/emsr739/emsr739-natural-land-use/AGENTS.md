# emsr739-natural-land-use: agent guide

EMSR739, Wildfires in Slovenia (Slovenia), activated 2024-07-18. AOIs: 01 Lipa.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR739_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 15
- `product_type`: `GRA` 15
- `notation`: `Not Applicable` 15
- `det_method`: `Automatic extraction` 15
- `damage_gra`: `Affected` 15
- `obj_type`: `3-Forests and Semi-natural Areas` 15
- `info`: `311-Broad-leaved forest` 7; `312-Coniferous forest` 4; `324-Transitional woodland shrub` 3; `313-Mixed forest` 1
- `dmg_src_name`: `Pleiades-1A-1B` 15
- `or_src_name`: `CLC` 15

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr739/emsr739-natural-land-use/emsr739-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR739](../README.md).
- AOI outlines: `aoi_number` joins [emsr739-analysis-extent](../emsr739-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
