# emsr843-observed-event: agent guide

EMSR843, Flood in Italy (Italy), activated 2025-09-22. AOIs: 01 Seveso, 02 Blevio.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR843_AOI01_DEL_MONIT01_v3.zip`, `EMSR843_AOI01_DEL_PRODUCT_v2.zip`, `EMSR843_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,072; `modelledEventA` 471; `maximumFloodExtentA` 395; `observedEventA` 221
- `product_type`: `DEL` 2,155; `GRA` 4
- `event_type`: `5-Flood` 1,083; `<null>` 1,072; `6-Mass Movement` 4
- `obj_desc`: `Riverine flood` 1,083; `Estimated Flood Depth` 1,072; `Debris, Rockfall` 2; `Mudflow` 2
- `notation`: `<null>` 1,072; `Flooded area` 611; `Maximum flood extent` 395; `Flood trace` 77; `Not Applicable` 4
- `det_method`: `Modelling` 1,938; `Semi-automatic extraction` 217; `Photo-interpretation` 4
- `dmg_src_name`: `Not Applicable` 1,938; `WorldView-2` 159; `SPOT-6-7` 58; `ESRI World Imagery` 4
- `value`: `<null>` 1,087; `Below 0.50` 785; `0.50 to 1.00` 201; `1.00 to 2.00` 67; `2.00 to 4.00` 19

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-observed-event/emsr843-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR843](../README.md).
- AOI outlines: `aoi_number` joins [emsr843-analysis-extent](../emsr843-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR843' selects these rows.
