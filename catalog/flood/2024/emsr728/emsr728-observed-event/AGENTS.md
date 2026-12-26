# emsr728-observed-event: agent guide

EMSR728, Flood in Germany (Germany), activated 2024-05-30. AOIs: 01 Stuttgart, 03 Regensburg, 04 Donauwoerth, 05 Landshut, 06 Landsberg am Lech, 07 Weiden in der Oberpfalz, 08 Cham, 09 Bogen.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR728_AOI01_DEL_MONIT01_v1.zip`, `EMSR728_AOI01_DEL_MONIT02_v1.zip`, `EMSR728_AOI01_DEL_PRODUCT_v2.zip`, `EMSR728_AOI03_DEL_MONIT01_v2.zip`, `EMSR728_AOI03_DEL_MONIT02_v2.zip`, `EMSR728_AOI03_DEL_MONIT03_v2.zip`, `EMSR728_AOI03_DEL_MONIT04_v3.zip`, `EMSR728_AOI03_DEL_MONIT05_v1.zip`, `EMSR728_AOI03_DEL_MONIT06_v1.zip`, `EMSR728_AOI04_DEL_MONIT01_v1.zip`, `EMSR728_AOI04_DEL_MONIT02_v1.zip`, `EMSR728_AOI04_DEL_MONIT03_v1.zip`, `EMSR728_AOI04_DEL_MONIT04_v1.zip`, `EMSR728_AOI04_DEL_PRODUCT_v2.zip`, `EMSR728_AOI05_DEL_MONIT01_v1.zip`, `EMSR728_AOI05_DEL_PRODUCT_v2.zip`, `EMSR728_AOI06_DEL_MONIT01_v1.zip`, `EMSR728_AOI06_DEL_PRODUCT_v2.zip`, `EMSR728_AOI07_DEL_MONIT01_v1.zip`, `EMSR728_AOI07_DEL_MONIT02_v2.zip`, `EMSR728_AOI07_DEL_MONIT03_v2.zip`, `EMSR728_AOI08_DEL_MONIT01_v1.zip`, `EMSR728_AOI08_DEL_PRODUCT_v2.zip`, `EMSR728_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 85,586; `maximumFloodExtentA` 8,049; `observedEventA` 6,500
- `product_type`: `DEL` 100,052; `GRA` 83
- `event_type`: `<null>` 85,586; `5-Flood` 14,549
- `obj_desc`: `Estimated Flood Depth` 85,586; `Riverine flood` 14,549
- `notation`: `<null>` 85,586; `Maximum flood extent` 8,049; `Flooded area` 6,092; `Flood trace` 408
- `det_method`: `Semi-automatic extraction` 99,299; `Photo-interpretation` 836
- `dmg_src_name`: `Not Applicable` 93,635; `COSMO-SkyMed Second Generation` 2,237; `Sentinel-2` 1,150; `Sentinel-1` 925; `PAZ-1` 919; `COSMO-SkyMed` 575; `RADARSAT-2` 427; `TerraSAR-X` 184; `Pleiades-1A-1B` 83
- `value`: `0.50 - 1.00` 37,774; `1.00 - 2.00` 21,335; `Below 0.50` 21,270; `<null>` 14,549; `2.00 - 4.00` 4,895; `4.00 - 6.00` 312

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-observed-event/emsr728-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR728](../README.md).
- AOI outlines: `aoi_number` joins [emsr728-analysis-extent](../emsr728-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR728' selects these rows.
