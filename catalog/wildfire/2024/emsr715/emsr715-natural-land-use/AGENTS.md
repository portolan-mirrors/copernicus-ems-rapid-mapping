# emsr715-natural-land-use: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_GRA_PRODUCT_v3.zip`, `EMSR715_AOI02_GRA_PRODUCT_v2.zip`, `EMSR715_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 7,865
- `product_type`: `GRA` 7,865
- `notation`: `Not Applicable` 7,865
- `det_method`: `Automatic extraction` 7,865
- `damage_gra`: `Affected` 7,865
- `obj_type`: `3-Forests and Semi-natural Areas` 6,978; `2-Agricultural Areas` 562; `998-Other` 298; `4-Wetlands` 27
- `info`: `32-Shrub and/or herbaceous vegetation association` 3,145; `31-Forests` 2,937; `311-Broad-leaved forest` 887; `24-Heterogeneous agricultural areas` 562; `998-Other` 298; `411-Inland marshes` 27; `333-Sparsely vegetated areas` 9
- `dmg_src_name`: `WorldView-2` 5,400; `Sentinel-2` 2,465
- `or_src_name`: `Copernicus Global Land Cover` 7,865

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-natural-land-use/emsr715-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- AOI outlines: `aoi_number` joins [emsr715-analysis-extent](../emsr715-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
