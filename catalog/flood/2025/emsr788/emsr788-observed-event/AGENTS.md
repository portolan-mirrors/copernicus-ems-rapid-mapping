# emsr788-observed-event: agent guide

EMSR788, Flood in Ille-et-Vilaine, France (France), activated 2025-01-29. AOIs: 01 Ille-et-vilaine, 02 Rennes, 03 Bruz, 04 Guichen, 05 Guipry-messac, 06 Redon.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR788_AOI01_DEL_MONIT01_v1.zip`, `EMSR788_AOI01_DEL_MONIT02_v1.zip`, `EMSR788_AOI01_DEL_MONIT03_v2.zip`, `EMSR788_AOI01_DEL_MONIT04_v2.zip`, `EMSR788_AOI01_DEL_MONIT05_v1.zip`, `EMSR788_AOI01_DEL_PRODUCT_v1.zip`, `EMSR788_AOI02_DEL_MONIT01_v2.zip`, `EMSR788_AOI02_DEL_MONIT02_v2.zip`, `EMSR788_AOI02_DEL_PRODUCT_v2.zip`, `EMSR788_AOI03_DEL_MONIT01_v1.zip`, `EMSR788_AOI03_DEL_MONIT02_v1.zip`, `EMSR788_AOI03_DEL_PRODUCT_v2.zip`, `EMSR788_AOI04_DEL_MONIT01_v1.zip`, `EMSR788_AOI04_DEL_MONIT02_v1.zip`, `EMSR788_AOI04_DEL_MONIT03_v1.zip`, `EMSR788_AOI04_DEL_PRODUCT_v1.zip`, `EMSR788_AOI05_DEL_MONIT01_v1.zip`, `EMSR788_AOI05_DEL_MONIT02_v3.zip`, `EMSR788_AOI05_DEL_PRODUCT_v1.zip`, `EMSR788_AOI06_DEL_MONIT01_v1.zip`, `EMSR788_AOI06_DEL_MONIT02_v1.zip`, `EMSR788_AOI06_DEL_MONIT03_v1.zip`, `EMSR788_AOI06_DEL_MONIT04_v1.zip`, `EMSR788_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 94,611; `maximumFloodExtentA` 15,231; `observedEventA` 13,384
- `product_type`: `DEL` 123,226
- `event_type`: `<null>` 94,611; `5-Flood` 28,615
- `obj_desc`: `Estimated Flood Depth` 94,611; `Riverine flood` 28,615
- `notation`: `<null>` 94,611; `Maximum flood extent` 15,231; `Flooded area` 13,384
- `det_method`: `Semi-automatic extraction` 123,226
- `dmg_src_name`: `Not Applicable` 109,842; `PAZ-1` 5,283; `COSMO-SkyMed Second Generation` 2,454; `RADARSAT-2` 1,943; `Sentinel-1` 1,834; `TerraSAR-X` 1,136; `COSMO-SkyMed` 510; `ICEYE` 224
- `value`: `0.50 - 1.00` 44,447; `<null>` 28,615; `Below 0.50` 25,652; `1.00 - 2.00` 19,870; `2.00 - 4.00` 3,944; `4.00 - 6.00` 698

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr788/emsr788-observed-event/emsr788-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR788](../README.md).
- AOI outlines: `aoi_number` joins [emsr788-analysis-extent](../emsr788-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR788' selects these rows.
