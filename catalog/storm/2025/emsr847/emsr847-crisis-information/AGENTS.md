# emsr847-crisis-information: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 13 Santiago de Cuba, 26 Arlington.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 18
- `product_type`: `GRA` 18
- `obj_desc`: `Blocked road / interruption` 18
- `notation`: `Not Applicable` 18
- `det_method`: `Photo-interpretation` 18
- `obj_type`: `Physical Barrier` 18
- `dmg_src_name`: `GeoEye-1` 12; `Pleiades Neo` 3; `WorldView-3` 3
- `or_src_name`: `GeoEye-1` 12; `Pleiades Neo` 6

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-crisis-information/emsr847-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
