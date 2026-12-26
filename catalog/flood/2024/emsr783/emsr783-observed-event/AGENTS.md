# emsr783-observed-event: agent guide

EMSR783, Flood in Scotland, United Kingdom (United Kingdom), activated 2024-12-30. AOIs: 01 Aviemore, 03 Crieff, 04 Aberfoyle.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR783_AOI01_DEL_MONIT01_v2.zip`, `EMSR783_AOI01_DEL_MONIT02_v2.zip`, `EMSR783_AOI01_DEL_PRODUCT_v3.zip`, `EMSR783_AOI03_DEL_PRODUCT_v1.zip`, `EMSR783_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 2,267; `observedEventA` 626; `maximumFloodExtentA` 410
- `product_type`: `DEL` 3,303
- `event_type`: `<null>` 2,267; `5-Flood` 1,036
- `obj_desc`: `Estimated Flood Depth` 2,267; `Riverine flood` 1,036
- `notation`: `<null>` 2,267; `Flooded area` 626; `Maximum flood extent` 410
- `det_method`: `Semi-automatic extraction` 3,303
- `dmg_src_name`: `Not Applicable` 2,677; `Sentinel-1` 347; `RCM` 173; `PAZ-1` 106
- `value`: `<null>` 1,036; `Below 0.50` 978; `1.00 - 2.00` 459; `0.50 - 1.00` 458; `2.00 - 4.00` 318; `4.00 - 6.00` 54

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr783/emsr783-observed-event/emsr783-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR783](../README.md).
- AOI outlines: `aoi_number` joins [emsr783-analysis-extent](../emsr783-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR783' selects these rows.
