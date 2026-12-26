# emsr657-observed-event: agent guide

EMSR657, Flood in Daugava River valley, Latvia (Latvia), activated 2023-03-31. AOIs: 01 DaugavaRiver.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR657_AOI01_DEL_MONIT01_v1.zip`, `EMSR657_AOI01_DEL_MONIT02_v1.zip`, `EMSR657_AOI01_DEL_MONIT03_v1.zip`, `EMSR657_AOI01_DEL_MONIT04_v1.zip`, `EMSR657_AOI01_DEL_MONIT05_v1.zip`, `EMSR657_AOI01_DEL_MONIT06_v1.zip`, `EMSR657_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,881
- `product_type`: `DEL` 1,881
- `event_type`: `5-Flood` 1,881
- `obj_desc`: `Riverine flood` 1,881
- `notation`: `Flooded area` 989; `Previous flooded area` 892
- `det_method`: `Semi-automatic extraction` 1,881
- `dmg_src_name`: `RADARSAT-2` 1,066; `Sentinel-1` 390; `PAZ-1` 328; `COSMO-SkyMed` 97

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr657/emsr657-observed-event/emsr657-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR657](../README.md).
- AOI outlines: `aoi_number` joins [emsr657-analysis-extent](../emsr657-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR657' selects these rows.
