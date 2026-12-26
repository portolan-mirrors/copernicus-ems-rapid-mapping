# emsr742-observed-event: agent guide

EMSR742, Storm in Latvia (Latvia), activated 2024-07-29. AOIs: 01 Jelgava, 03 Bauska.

Layers `observedEventA`, `maximumFloodExtentA`, `floodDepthA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR742_AOI01_DEL_MONIT01_v1.zip`, `EMSR742_AOI01_DEL_MONIT02_v2.zip`, `EMSR742_AOI01_GRA_PRODUCT_v1.zip`, `EMSR742_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 795; `maximumFloodExtentA` 595; `floodDepthA` 503
- `product_type`: `DEL` 1,470; `GRA` 423
- `event_type`: `5-Flood` 1,390; `<null>` 503
- `obj_desc`: `Riverine flood` 1,390; `Estimated Flood Depth` 503
- `notation`: `Maximum flood extent` 595; `Flooded area` 524; `<null>` 503; `Flood trace` 271
- `det_method`: `Semi-automatic extraction` 1,470; `Photo-interpretation` 423
- `dmg_src_name`: `Not Applicable` 1,098; `GeoEye-1` 423; `COSMO-SkyMed` 353; `ICEYE` 19
- `value`: `<null>` 1,390; `Below 0.50` 332; `0.50 - 1.00` 62; `1.00 - 2.00` 42; `2.00 - 4.00` 41; `4.00 - 6.00` 26

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-observed-event/emsr742-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR742](../README.md).
- AOI outlines: `aoi_number` joins [emsr742-analysis-extent](../emsr742-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR742' selects these rows.
