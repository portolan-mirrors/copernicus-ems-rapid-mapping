# emsr865-observed-event: agent guide

EMSR865, Flood in Cordoba, Colombia (Colombia), activated 2026-02-11. AOIs: 01 Monterìa.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR865_AOI01_DEL_MONIT01_v1.zip`, `EMSR865_AOI01_DEL_MONIT02_v1.zip`, `EMSR865_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 49,786; `modelledEventA` 18,517; `maximumFloodExtentA` 11,506; `observedEventA` 10,949
- `product_type`: `DEL` 90,758
- `event_type`: `<null>` 49,786; `5-Flood` 40,972
- `obj_desc`: `Estimated Flood Depth` 49,786; `Riverine flood` 40,972
- `notation`: `<null>` 49,786; `Flooded area` 29,466; `Maximum flood extent` 11,506
- `det_method`: `Modelling` 79,809; `Semi-automatic extraction` 10,949
- `dmg_src_name`: `Not Applicable` 79,809; `Sentinel-1` 10,949
- `value`: `<null>` 40,972; `Below 0.50` 24,032; `0.50 to 1.00` 11,143; `1.00 to 2.00` 8,803; `2.00 to 4.00` 5,188; `Above 4.00` 620

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr865/emsr865-observed-event/emsr865-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR865](../README.md).
- AOI outlines: `aoi_number` joins [emsr865-analysis-extent](../emsr865-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR865' selects these rows.
