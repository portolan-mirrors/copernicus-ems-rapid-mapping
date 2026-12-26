# emsr761-observed-event: agent guide

EMSR761, Flood in Dresden, Germany (Germany), activated 2024-09-18. AOIs: 01 Dresden.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR761_AOI01_DEL_MONIT01_v1.zip`, `EMSR761_AOI01_DEL_MONIT02_v1.zip`, `EMSR761_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 2,475; `observedEventA` 315; `maximumFloodExtentA` 178
- `product_type`: `DEL` 2,968
- `event_type`: `<null>` 2,475; `5-Flood` 493
- `obj_desc`: `Estimated Flood Depth` 2,475; `Riverine flood` 493
- `notation`: `<null>` 2,475; `Flooded area` 296; `Maximum flood extent` 178; `Flood trace` 19
- `det_method`: `Semi-automatic extraction` 2,968
- `dmg_src_name`: `Not Applicable` 1,559; `COSMO-SkyMed Second Generation` 1,318; `WorldView-2` 61; `PAZ-1` 30
- `value`: `4.00 - 6.00` 771; `Below 0.50` 705; `<null>` 493; `0.50 - 1.00` 453; `1.00 - 2.00` 280; `2.00 - 4.00` 266

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr761/emsr761-observed-event/emsr761-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR761](../README.md).
- AOI outlines: `aoi_number` joins [emsr761-analysis-extent](../emsr761-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR761' selects these rows.
