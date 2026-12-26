# emsr887-natural-land-use: agent guide

EMSR887, Wildfire in Congosto, Spain (Spain), activated 2026-07-03. AOIs: 01 Congosto.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR887_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 287
- `product_type`: `GRA` 287
- `notation`: `Not Applicable` 287
- `det_method`: `Automatic extraction` 287
- `damage_gra`: `Affected` 287
- `obj_type`: `3-Forests and Semi-natural Areas` 287
- `info`: `312-Coniferous forest` 184; `311-Broad-leaved forest` 70; `324-Transitional woodland shrub` 33
- `dmg_src_name`: `Legion` 287
- `or_src_name`: `CLC` 287

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr887/emsr887-natural-land-use/emsr887-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR887](../README.md).
- AOI outlines: `aoi_number` joins [emsr887-analysis-extent](../emsr887-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
