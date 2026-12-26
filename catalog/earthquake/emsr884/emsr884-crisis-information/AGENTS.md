# emsr884-crisis-information: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 02 Caracas, 12 Caraballeda.

Layers `ancillaryCrisisInfoP`, `ancillaryCrisisInfoA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI02_GRA_MONIT01_v2.zip`, `EMSR884_AOI12_GRA_MONIT01_v3.zip`, `EMSR884_AOI12_GRA_MONIT02_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 147; `ancillaryCrisisInfoA` 12
- `product_type`: `GRA` 159
- `obj_desc`: `Blocked road / interruption` 108; `Temporary camp` 51
- `notation`: `Not Applicable` 159
- `det_method`: `Photo-interpretation` 159
- `obj_type`: `Physical Barrier` 108; `Camp` 51
- `dmg_src_name`: `Legion` 138; `GeoEye-1` 19; `Pleiades Neo` 2
- `or_src_name`: `Pleiades Neo` 108; `Legion` 32; `GeoEye-1` 19

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-crisis-information/emsr884-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- AOI outlines: `aoi_number` joins [emsr884-analysis-extent](../emsr884-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
