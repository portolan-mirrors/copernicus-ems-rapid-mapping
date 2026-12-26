# emsr718-observed-event: agent guide

EMSR718, Flood in Ireland (Ireland), activated 2024-04-12. AOIs: 02 Lough Funshinagh.

Layers `waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR718_AOI02_DEL_MONIT01_v2.zip`, `EMSR718_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 1,224; `waterExtentA` 308; `observedEventA` 195; `maximumWaterExtentA` 78
- `product_type`: `DEL` 1,805
- `event_type`: `<null>` 1,610; `5-Flood` 195
- `obj_desc`: `Water Depth` 1,224; `Water Extent` 308; `Riverine flood` 195; `Maximum Water Extent` 78
- `notation`: `<null>` 1,224; `Not Applicable` 386; `Flooded area` 195
- `det_method`: `Semi-automatic extraction` 1,805
- `dmg_src_name`: `Not Applicable` 1,610; `COSMO-SkyMed` 104; `PAZ-1` 91
- `value`: `<null>` 581; `0.50 - 1.00` 462; `1.00 - 2.00` 380; `0.15 - 0.50` 365; `2.00 - 4.00` 17

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr718/emsr718-observed-event/emsr718-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR718](../README.md).
- AOI outlines: `aoi_number` joins [emsr718-analysis-extent](../emsr718-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR718' selects these rows.
