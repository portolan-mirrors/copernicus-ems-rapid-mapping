# emsr851-crisis-information: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 03 Mahaveli Ganga River.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI03_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `DEL` 1
- `obj_desc`: `Blocked road / interruption` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Physical Barrier` 1
- `dmg_src_name`: `Legion` 1
- `or_src_name`: `Legion` 1

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-crisis-information/emsr851-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- AOI outlines: `aoi_number` joins [emsr851-analysis-extent](../emsr851-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
