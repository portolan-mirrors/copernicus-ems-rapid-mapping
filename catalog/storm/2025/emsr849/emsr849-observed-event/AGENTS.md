# emsr849-observed-event: agent guide

EMSR849, Storm Claudia in Ireland (Ireland), activated 2025-11-14. AOIs: 01 Athlone, 02 Mountmellick, 03 Durrow, 04 Tipperary.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR849_AOI01_DEL_MONIT01_v1.zip`, `EMSR849_AOI01_DEL_MONIT02_v2.zip`, `EMSR849_AOI01_DEL_PRODUCT_v2.zip`, `EMSR849_AOI02_DEL_MONIT01_v1.zip`, `EMSR849_AOI02_DEL_MONIT02_v1.zip`, `EMSR849_AOI02_DEL_MONIT03_v1.zip`, `EMSR849_AOI02_DEL_PRODUCT_v1.zip`, `EMSR849_AOI03_DEL_MONIT01_v1.zip`, `EMSR849_AOI03_DEL_MONIT02_v1.zip`, `EMSR849_AOI03_DEL_MONIT03_v1.zip`, `EMSR849_AOI03_DEL_PRODUCT_v1.zip`, `EMSR849_AOI04_DEL_MONIT01_v1.zip`, `EMSR849_AOI04_DEL_MONIT02_v1.zip`, `EMSR849_AOI04_DEL_MONIT03_v1.zip`, `EMSR849_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 34,502; `observedEventA` 7,523; `modelledEventA` 6,379; `maximumFloodExtentA` 4,658
- `product_type`: `DEL` 53,062
- `event_type`: `<null>` 34,502; `5-Flood` 18,560
- `obj_desc`: `Estimated Flood Depth` 34,502; `Riverine flood` 18,016; `Flash flood` 337; `Riverine Flood` 207
- `notation`: `<null>` 34,502; `Flooded area` 13,695; `Maximum flood extent` 4,658; `Flooded Area` 207
- `det_method`: `Modelling` 45,539; `Semi-automatic extraction` 7,523
- `dmg_src_name`: `Not Applicable` 45,539; `Sentinel-1` 3,955; `ICEYE` 3,568
- `value`: `<null>` 18,560; `Below 0.50` 13,633; `2.00 to 4.00` 7,282; `0.50 to 1.00` 6,441; `1.00 to 2.00` 5,699; `Above 4.00` 1,447

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr849/emsr849-observed-event/emsr849-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR849](../README.md).
- AOI outlines: `aoi_number` joins [emsr849-analysis-extent](../emsr849-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR849' selects these rows.
