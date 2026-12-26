# emsr805-observed-event: agent guide

EMSR805, Tropical Cyclone ERICK-25 in Mexico (Mexico), activated 2025-06-19. AOIs: 01 Acapulco, 03 Corralero.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR805_AOI01_DEL_MONIT01_v1.zip`, `EMSR805_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,528; `observedEventA` 537
- `product_type`: `DEL` 2,065
- `event_type`: `<null>` 1,528; `5-Flood` 537
- `obj_desc`: `Estimated Flood Depth` 1,528; `Riverine flood` 537
- `notation`: `<null>` 1,528; `Flooded area` 537
- `det_method`: `Semi-automatic extraction` 2,065
- `dmg_src_name`: `Not Applicable` 1,528; `COSMO-SkyMed` 339; `ICEYE` 154; `Sentinel-1` 44
- `value`: `Below 0.50` 791; `<null>` 537; `0.50 - 1.00` 283; `1.00 - 2.00` 202; `2.00 - 4.00` 165; `4.00 - 6.00` 87

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr805/emsr805-observed-event/emsr805-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR805](../README.md).
- AOI outlines: `aoi_number` joins [emsr805-analysis-extent](../emsr805-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR805' selects these rows.
