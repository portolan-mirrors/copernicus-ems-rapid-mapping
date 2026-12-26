# emsr726-natural-land-use: agent guide

EMSR726, Forest Fires in Toledo District, Belize (Belize), activated 2024-05-23. AOIs: 02 San Pedro Columbia, 04 Otoxha.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR726_AOI02_GRA_PRODUCT_v1.zip`, `EMSR726_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 5,459
- `product_type`: `GRA` 5,459
- `notation`: `Not Applicable` 5,459
- `det_method`: `Automatic extraction` 5,459
- `damage_gra`: `Affected` 5,459
- `obj_type`: `3-Forests and Semi-natural Areas` 4,815; `2-Agricultural Areas` 544; `4-Wetlands` 100
- `info`: `31-Forests` 2,824; `311-Broad-leaved forest` 1,672; `24-Heterogeneous agricultural areas` 544; `32-Shrub and/or herbaceous vegetation association` 319; `411-Inland marshes` 100
- `dmg_src_name`: `WorldView-3` 3,733; `SPOT-6-7` 1,726
- `or_src_name`: `Copernicus Global Land Cover` 5,459

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-natural-land-use/emsr726-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR726](../README.md).
- AOI outlines: `aoi_number` joins [emsr726-analysis-extent](../emsr726-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
