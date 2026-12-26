# emsr814-crisis-information: agent guide

EMSR814, Earthquake in Guatemala (Guatemala), activated 2025-07-09. AOIs: 03 Santa maria de Jesus, 12 Palin.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR814_AOI03_GRA_PRODUCT_v1.zip`, `EMSR814_AOI12_GRA_MONIT01_v1.zip`, `EMSR814_AOI12_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 52
- `product_type`: `GRA` 52
- `obj_desc`: `Blocked road / interruption` 52
- `notation`: `Not Applicable` 52
- `det_method`: `Photo-interpretation` 52
- `obj_type`: `Physical Barrier` 52
- `dmg_src_name`: `Pleiades Neo` 47; `Pleiades-1A-1B` 5
- `or_src_name`: `Pleiades Neo` 47; `Pleiades-1A-1B` 5

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-crisis-information/emsr814-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR814](../README.md).
- AOI outlines: `aoi_number` joins [emsr814-analysis-extent](../emsr814-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
