# emsr935-observed-event: agent guide

EMSR935, Flood in Alicante-Valencia Regions, Spain (Spain), activated 2026-10-19. AOIs: 01 Moraira, 02 Gandia.

Layers `observedEventA`, `floodDepthA`, `modelledEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR935_AOI01_DEL_PRODUCT_v1.zip`, `EMSR935_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,678; `floodDepthA` 524; `modelledEventA` 334
- `product_type`: `GRA` 1,676; `DEL` 860
- `event_type`: `5-Flood` 2,012; `<null>` 524
- `obj_desc`: `Riverine flood` 2,012; `Estimated Flood Depth` 524
- `notation`: `Flooded area` 1,947; `<null>` 524; `Flood trace` 65
- `det_method`: `Semi-automatic extraction` 1,677; `Modelling` 858; `Photo-interpretation` 1
- `dmg_src_name`: `GeoEye-1` 1,642; `Not Applicable` 858; `SPOT-6-7` 36
- `value`: `<null>` 2,012; `Below 0.50` 238; `0.50 to 1.00` 226; `1.00 to 2.00` 55; `2.00 to 4.00` 5

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-observed-event/emsr935-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR935](../README.md).
- AOI outlines: `aoi_number` joins [emsr935-analysis-extent](../emsr935-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR935' selects these rows.
