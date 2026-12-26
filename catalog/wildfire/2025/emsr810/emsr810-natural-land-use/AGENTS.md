# emsr810-natural-land-use: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 174
- `product_type`: `GRA` 174
- `notation`: `Not Applicable` 174
- `det_method`: `Automatic extraction` 174
- `damage_gra`: `Affected` 174
- `obj_type`: `3-Forests and Semi-natural Areas` 114; `2-Agricultural Areas` 60
- `info`: `312-Coniferous forest` 62; `211-Non-irrigated arable land` 59; `324-Transitional woodland shrub` 20; `313-Mixed forest` 19; `322-Moors and heathland` 11; `311-Broad-leaved forest` 2; `231-Pastures` 1
- `dmg_src_name`: `Pleiades-1A-1B` 174
- `or_src_name`: `CLC` 174

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-natural-land-use/emsr810-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- AOI outlines: `aoi_number` joins [emsr810-analysis-extent](../emsr810-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
