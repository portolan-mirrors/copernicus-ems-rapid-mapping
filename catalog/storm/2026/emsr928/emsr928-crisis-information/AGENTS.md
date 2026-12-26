# emsr928-crisis-information: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI01_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`, `EMSR928_AOI04_GRA_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 43
- `product_type`: `GRA` 43
- `obj_desc`: `Blocked road / interruption` 43
- `notation`: `Not Applicable` 43
- `det_method`: `Photo-interpretation` 43
- `obj_type`: `Physical Barrier` 43
- `dmg_src_name`: `Plane Imagery` 43
- `or_src_name`: `Plane Imagery` 43

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-crisis-information/emsr928-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- AOI outlines: `aoi_number` joins [emsr928-analysis-extent](../emsr928-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
