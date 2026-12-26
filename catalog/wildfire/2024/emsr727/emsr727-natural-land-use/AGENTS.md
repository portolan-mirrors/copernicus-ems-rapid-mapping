# emsr727-natural-land-use: agent guide

EMSR727, Wildfires in Guatemala (Guatemala), activated 2024-05-24. AOIs: 04 El Peru, 08 Jacaltenango.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR727_AOI04_GRA_PRODUCT_v1.zip`, `EMSR727_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 8,777
- `product_type`: `GRA` 8,777
- `notation`: `Not Applicable` 8,777
- `det_method`: `Automatic extraction` 8,777
- `damage_gra`: `Affected` 8,777
- `obj_type`: `3-Forests and Semi-natural Areas` 6,615; `2-Agricultural Areas` 1,774; `4-Wetlands` 342; `998-Other` 46
- `info`: `311-Broad-leaved forest` 3,092; `31-Forests` 2,986; `24-Heterogeneous agricultural areas` 1,774; `32-Shrub and/or herbaceous vegetation association` 527; `411-Inland marshes` 342; `998-Other` 46; `313-Mixed forest` 10
- `dmg_src_name`: `WorldView-3` 8,396; `Sentinel-2` 381
- `or_src_name`: `Copernicus Global Land Cover` 8,777

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-natural-land-use/emsr727-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR727](../README.md).
- AOI outlines: `aoi_number` joins [emsr727-analysis-extent](../emsr727-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
