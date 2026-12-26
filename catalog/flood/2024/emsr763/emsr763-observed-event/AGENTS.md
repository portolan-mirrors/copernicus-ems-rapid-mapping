# emsr763-observed-event: agent guide

EMSR763, Flood in Germany (Germany), activated 2024-09-20. AOIs: 01 BRANDENBURG.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR763_AOI01_DEL_MONIT01_v1.zip`, `EMSR763_AOI01_DEL_MONIT02_v1.zip`, `EMSR763_AOI01_DEL_MONIT03_v1.zip`, `EMSR763_AOI01_DEL_MONIT04_v1.zip`, `EMSR763_AOI01_DEL_MONIT06_v1.zip`, `EMSR763_AOI01_DEL_MONIT07_v1.zip`, `EMSR763_AOI01_DEL_MONIT08_v1.zip`, `EMSR763_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 20,889; `observedEventA` 2,575; `maximumFloodExtentA` 1,865
- `product_type`: `DEL` 25,329
- `event_type`: `<null>` 20,889; `5-Flood` 4,440
- `obj_desc`: `Estimated Flood Depth` 20,889; `Riverine flood` 4,440
- `notation`: `<null>` 20,889; `Flooded area` 2,575; `Maximum flood extent` 1,865
- `det_method`: `Semi-automatic extraction` 25,329
- `dmg_src_name`: `Not Applicable` 22,754; `PAZ-1` 1,308; `Sentinel-1` 626; `COSMO-SkyMed Second Generation` 481; `COSMO-SkyMed` 160
- `value`: `2.00 - 4.00` 8,533; `<null>` 4,440; `0.50 - 1.00` 4,390; `Below 0.50` 4,218; `1.00 - 2.00` 3,291; `4.00 - 6.00` 457

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr763/emsr763-observed-event/emsr763-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR763](../README.md).
- AOI outlines: `aoi_number` joins [emsr763-analysis-extent](../emsr763-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR763' selects these rows.
