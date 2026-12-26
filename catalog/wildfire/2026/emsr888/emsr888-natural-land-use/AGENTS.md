# emsr888-natural-land-use: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 576
- `product_type`: `GRA` 576
- `notation`: `Not Applicable` 576
- `det_method`: `Automatic extraction` 576
- `damage_gra`: `Affected` 576
- `obj_type`: `3-Forests and Semi-natural Areas` 381; `2-Agricultural Areas` 143; `998-Other` 52
- `info`: `311-Broad-leaved forest` 321; `211-Non-irrigated arable land` 143; `998-Other` 52; `312-Coniferous forest` 43; `324-Transitional woodland shrub` 17
- `dmg_src_name`: `Legion` 576
- `or_src_name`: `CLC` 576

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-natural-land-use/emsr888-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- AOI outlines: `aoi_number` joins [emsr888-analysis-extent](../emsr888-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
