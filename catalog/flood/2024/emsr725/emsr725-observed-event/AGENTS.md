# emsr725-observed-event: agent guide

EMSR725, Flood in Sweden (Sweden), activated 2024-05-20. AOIs: 03 Overtornea, 04 Overkalix.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR725_AOI03_DEL_PRODUCT_v1.zip`, `EMSR725_AOI03_FEP_PRODUCT_v1.zip`, `EMSR725_AOI04_DEL_MONIT01_v1.zip`, `EMSR725_AOI04_DEL_PRODUCT_v1.zip`, `EMSR725_AOI04_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 9,583; `observedEventA` 305; `maximumFloodExtentA` 45
- `product_type`: `DEL` 9,789; `FEP` 144
- `event_type`: `<null>` 9,583; `5-Flood` 350
- `obj_desc`: `Estimated Flood Depth` 9,583; `Riverine flood` 350
- `notation`: `<null>` 9,583; `Flooded area` 305; `Maximum flood extent` 45
- `det_method`: `Semi-automatic extraction` 9,933
- `dmg_src_name`: `Not Applicable` 9,628; `Sentinel-1` 144; `PAZ-1` 100; `TerraSAR-X` 61
- `value`: `0.50 - 1.00` 5,445; `Below 0.50` 2,328; `1.00 - 2.00` 1,675; `<null>` 350; `2.00 - 4.00` 135

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr725/emsr725-observed-event/emsr725-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR725](../README.md).
- AOI outlines: `aoi_number` joins [emsr725-analysis-extent](../emsr725-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR725' selects these rows.
