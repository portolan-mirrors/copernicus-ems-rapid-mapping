# emsr794-observed-event: agent guide

EMSR794, Flood in Madrid, Toledo and Guadalajara Provinces, Spain (Spain), activated 2025-03-12. AOIs: 01 Talavera de la Reina, 02 Guadalajara.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR794_AOI01_DEL_PRODUCT_v1.zip`, `EMSR794_AOI01_FEP_PRODUCT_v1.zip`, `EMSR794_AOI02_DEL_MONIT01_v1.zip`, `EMSR794_AOI02_DEL_PRODUCT_v1.zip`, `EMSR794_AOI02_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 8,092; `observedEventA` 1,231; `maximumFloodExtentA` 129
- `product_type`: `DEL` 8,753; `FEP` 699
- `event_type`: `<null>` 8,092; `5-Flood` 1,360
- `obj_desc`: `Estimated Flood Depth` 8,092; `Riverine flood` 696; `Flash flood` 664
- `notation`: `<null>` 8,092; `Flooded area` 1,231; `Maximum flood extent` 129
- `det_method`: `Semi-automatic extraction` 9,452
- `dmg_src_name`: `Not Applicable` 6,021; `ICEYE` 2,336; `Sentinel-1` 699; `PAZ-1` 396
- `value`: `0.50 - 1.00` 3,905; `Below 0.50` 2,043; `1.00 - 2.00` 1,627; `<null>` 1,360; `2.00 - 4.00` 453; `4.00 - 6.00` 64

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr794/emsr794-observed-event/emsr794-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR794](../README.md).
- AOI outlines: `aoi_number` joins [emsr794-analysis-extent](../emsr794-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR794' selects these rows.
