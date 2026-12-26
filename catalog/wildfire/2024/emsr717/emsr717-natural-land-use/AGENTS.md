# emsr717-natural-land-use: agent guide

EMSR717, Wildfires in Mexico (Mexico), activated 2024-04-06. AOIs: 01 Benito Juarez, 02 La Ciruela.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR717_AOI01_GRA_PRODUCT_v1.zip`, `EMSR717_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 4,805
- `product_type`: `GRA` 4,805
- `notation`: `Not Applicable` 4,805
- `det_method`: `Automatic extraction` 4,805
- `damage_gra`: `Affected` 4,805
- `obj_type`: `3-Forests and Semi-natural Areas` 4,519; `2-Agricultural Areas` 285; `998-Other` 1
- `info`: `31-Forests` 2,089; `311-Broad-leaved forest` 2,036; `24-Heterogeneous agricultural areas` 285; `32-Shrub and/or herbaceous vegetation association` 272; `313-Mixed forest` 122; `998-Other` 1
- `dmg_src_name`: `WorldView-2` 4,805
- `or_src_name`: `Copernicus Global Land Cover` 4,805

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-natural-land-use/emsr717-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR717](../README.md).
- AOI outlines: `aoi_number` joins [emsr717-analysis-extent](../emsr717-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
