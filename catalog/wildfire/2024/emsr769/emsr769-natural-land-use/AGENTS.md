# emsr769-natural-land-use: agent guide

EMSR769, Wildfire in Geraki, Greece (Greece), activated 2024-10-04. AOIs: 01 Geraki.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR769_AOI01_GRA_MONIT01_v1.zip`, `EMSR769_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 221
- `product_type`: `GRA` 221
- `notation`: `Not Applicable` 221
- `det_method`: `Automatic extraction` 221
- `damage_gra`: `Affected` 221
- `obj_type`: `2-Agricultural Areas` 190; `3-Forests and Semi-natural Areas` 31
- `info`: `242-Complex cultivation patterns` 75; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 57; `221-Vineyards` 52; `313-Mixed forest` 24; `324-Transitional woodland shrub` 7; `223-Olive groves` 6
- `dmg_src_name`: `Pleiades-1A-1B` 221
- `or_src_name`: `CLC` 221

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr769/emsr769-natural-land-use/emsr769-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR769](../README.md).
- AOI outlines: `aoi_number` joins [emsr769-analysis-extent](../emsr769-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
