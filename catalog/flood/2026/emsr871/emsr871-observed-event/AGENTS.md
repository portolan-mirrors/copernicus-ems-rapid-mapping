# emsr871-observed-event: agent guide

EMSR871, Flood in Abruzzo, Molise and Basilicata regions, Italy (Italy), activated 2026-04-01. AOIs: 01 Romualdi, 02 Montero di Bisaccia, 03 San Paolo di Civitate, 04 Pisticci.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR871_AOI01_DEL_MONIT02_v1.zip`, `EMSR871_AOI01_DEL_PRODUCT_v2.zip`, `EMSR871_AOI01_FEP_PRODUCT_v1.zip`, `EMSR871_AOI01_GRA_PRODUCT_v1.zip`, `EMSR871_AOI02_DEL_PRODUCT_v2.zip`, `EMSR871_AOI02_FEP_PRODUCT_v2.zip`, `EMSR871_AOI03_DEL_MONIT01_v1.zip`, `EMSR871_AOI03_DEL_PRODUCT_v1.zip`, `EMSR871_AOI04_DEL_MONIT01_v1.zip`, `EMSR871_AOI04_DEL_PRODUCT_v1.zip`, `EMSR871_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,188; `observedEventA` 1,015; `modelledEventA` 368; `maximumFloodExtentA` 225
- `product_type`: `DEL` 2,360; `GRA` 402; `FEP` 34
- `event_type`: `5-Flood` 1,608; `<null>` 1,188
- `obj_desc`: `Riverine flood` 1,608; `Estimated Flood Depth` 1,188
- `notation`: `Flooded area` 1,281; `<null>` 1,188; `Maximum flood extent` 225; `Flood trace` 102
- `det_method`: `Modelling` 1,781; `Semi-automatic extraction` 901; `Photo-interpretation` 114
- `dmg_src_name`: `Not Applicable` 1,781; `Sentinel-1` 365; `Legion` 299; `TerraSAR-X` 248; `WorldView-3` 103
- `value`: `<null>` 1,608; `Below 0.50` 805; `0.50 to 1.00` 277; `1.00 to 2.00` 90; `2.00 to 4.00` 14; `Above 4.00` 2

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-observed-event/emsr871-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR871](../README.md).
- AOI outlines: `aoi_number` joins [emsr871-analysis-extent](../emsr871-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR871' selects these rows.
