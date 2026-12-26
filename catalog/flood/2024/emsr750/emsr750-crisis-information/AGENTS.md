# emsr750-crisis-information: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 02 Khor Maluqirm.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI02_GRA_MONIT01_v1.zip`, `EMSR750_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 26
- `product_type`: `GRA` 26
- `obj_desc`: `Blocked road / interruption` 26
- `notation`: `Not Applicable` 26
- `det_method`: `Photo-interpretation` 26
- `obj_type`: `Physical Barrier` 26
- `dmg_src_name`: `Pleiades-1A-1B` 26
- `or_src_name`: `Pleiades-1A-1B` 26

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-crisis-information/emsr750-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- AOI outlines: `aoi_number` joins [emsr750-analysis-extent](../emsr750-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
