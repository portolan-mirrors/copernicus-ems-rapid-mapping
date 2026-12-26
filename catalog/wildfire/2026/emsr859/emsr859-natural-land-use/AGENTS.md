# emsr859-natural-land-use: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 01 San Rosendo, 02 Chiguaihue, 04 Conception.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI01_GRA_PRODUCT_v3.zip`, `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 8,771
- `product_type`: `GRA` 8,771
- `notation`: `Not Applicable` 8,771
- `det_method`: `Automatic extraction` 7,969; `Semi-automatic extraction` 802
- `damage_gra`: `Affected` 8,771
- `obj_type`: `3-Forests and Semi-natural Areas` 7,969; `2-Agricultural Areas` 576; `4-Wetlands` 149; `998-Other` 77
- `info`: `311-Broad-leaved forest` 4,101; `31-Forests` 2,872; `32-Shrub and/or herbaceous vegetation association` 995; `24-Heterogeneous agricultural areas` 576; `411-Inland marshes` 149; `998-Other` 77; `333-Sparsely vegetated areas` 1
- `dmg_src_name`: `SPOT-6-7` 7,983; `PlanetScope` 788
- `or_src_name`: `Copernicus Global Land Cover` 8,771

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-natural-land-use/emsr859-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- AOI outlines: `aoi_number` joins [emsr859-analysis-extent](../emsr859-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
