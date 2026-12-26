# emsr811-natural-land-use: agent guide

EMSR811, Wildfire in Latakia, Syria (Syria), activated 2025-07-07. AOIs: 01 Turkmen Mountain.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR811_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 7,462
- `product_type`: `GRA` 7,462
- `notation`: `Not Applicable` 7,462
- `det_method`: `Automatic extraction` 7,462
- `damage_gra`: `Affected` 7,462
- `obj_type`: `3-Forests and Semi-natural Areas` 7,083; `2-Agricultural Areas` 305; `998-Other` 74
- `info`: `312-Coniferous forest` 3,130; `31-Forests` 2,710; `32-Shrub and/or herbaceous vegetation association` 1,199; `24-Heterogeneous agricultural areas` 305; `998-Other` 74; `311-Broad-leaved forest` 32; `313-Mixed forest` 12
- `dmg_src_name`: `GeoEye-1` 7,462
- `or_src_name`: `Copernicus Global Land Cover` 7,462

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-natural-land-use/emsr811-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR811](../README.md).
- AOI outlines: `aoi_number` joins [emsr811-analysis-extent](../emsr811-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
