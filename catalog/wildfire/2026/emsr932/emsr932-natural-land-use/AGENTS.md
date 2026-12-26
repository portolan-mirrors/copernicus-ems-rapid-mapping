# emsr932-natural-land-use: agent guide

EMSR932, Wildfire in Huelva Province, Spain (Spain), activated 2026-09-15. AOIs: 01 Santa Barbara de Casa.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR932_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 36
- `product_type`: `GRA` 36
- `notation`: `Not Applicable` 36
- `det_method`: `Automatic extraction` 36
- `damage_gra`: `Affected` 36
- `obj_type`: `2-Agricultural Areas` 24; `3-Forests and Semi-natural Areas` 12
- `info`: `244-Agro-forestry areas` 24; `311-Broad-leaved forest` 12
- `dmg_src_name`: `Legion` 36
- `or_src_name`: `CLC` 36

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr932/emsr932-natural-land-use/emsr932-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR932](../README.md).
- AOI outlines: `aoi_number` joins [emsr932-analysis-extent](../emsr932-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
