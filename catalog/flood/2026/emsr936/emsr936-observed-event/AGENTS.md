# emsr936-observed-event: agent guide

EMSR936, Flood in Ecuador (Ecuador), activated 2026-11-16. AOIs: 01 Milagro.

Layers `observedEventA`, `floodDepthA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR936_AOI01_DEL_MONIT01_v1.zip`, `EMSR936_AOI01_DEL_PRODUCT_v1.zip`, `EMSR936_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 467; `floodDepthA` 335; `modelledEventA` 230; `maximumFloodExtentA` 132
- `product_type`: `DEL` 979; `FEP` 185
- `event_type`: `5-Flood` 829; `<null>` 335
- `obj_desc`: `Riverine flood` 829; `Estimated Flood Depth` 335
- `notation`: `Flooded area` 697; `<null>` 335; `Maximum flood extent` 132
- `det_method`: `Modelling` 697; `Semi-automatic extraction` 467
- `dmg_src_name`: `Not Applicable` 697; `Sentinel-1` 286; `TerraSAR-X` 181
- `value`: `<null>` 829; `Below 0.50` 243; `0.50 to 1.00` 80; `1.00 to 2.00` 12

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr936/emsr936-observed-event/emsr936-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR936](../README.md).
- AOI outlines: `aoi_number` joins [emsr936-analysis-extent](../emsr936-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR936' selects these rows.
