# emsr698-observed-event: agent guide

EMSR698, Flood in Scotland, United Kingdom (United Kingdom), activated 2023-10-07. AOIs: 01 River Spey, 02 River Tay, 03 Kelvin-Teith.

Layers `waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR698_AOI01_DEL_MONIT01_v3.zip`, `EMSR698_AOI01_DEL_PRODUCT_v5.zip`, `EMSR698_AOI02_DEL_MONIT01_v4.zip`, `EMSR698_AOI02_DEL_PRODUCT_v3.zip`, `EMSR698_AOI03_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 30,898; `waterExtentA` 1,251; `observedEventA` 648; `maximumWaterExtentA` 629
- `product_type`: `DEL` 33,426
- `event_type`: `<null>` 32,778; `5-Flood` 648
- `obj_desc`: `Water Depth` 30,898; `Water Extent` 1,251; `Maximum Water Extent` 629; `Riverine flood` 525; `Flash flood` 123
- `notation`: `<null>` 30,898; `Not Applicable` 1,880; `Flooded area` 648
- `det_method`: `Semi-automatic extraction` 33,426
- `dmg_src_name`: `Not Applicable` 32,778; `Sentinel-1` 648
- `value`: `0.50 - 1.00` 10,567; `0.15 - 0.50` 9,996; `1.00 - 2.00` 7,618; `<null>` 2,528; `2.00 - 4.00` 2,446; `4.00 - 6.00` 271

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr698/emsr698-observed-event/emsr698-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR698](../README.md).
- AOI outlines: `aoi_number` joins [emsr698-analysis-extent](../emsr698-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR698' selects these rows.
