# emsr835-observed-event: agent guide

EMSR835, Wildfire in Ipeiros, Greece (Greece), activated 2025-08-12. AOIs: 01 Gymnotopos.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR835_AOI01_DEL_MONIT01_v1.zip`, `EMSR835_AOI01_DEL_MONIT02_v2.zip`, `EMSR835_AOI01_DEL_PRODUCT_v2.zip`, `EMSR835_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,264; `observedEventP` 51; `observedEventL` 38
- `product_type`: `DEL` 2,338; `FEP` 15
- `event_type`: `8-Wildfire` 2,353
- `obj_desc`: `Forest Fire` 2,353
- `notation`: `Burnt area` 2,264; `Active Flames` 51; `Fire Fronts` 38
- `det_method`: `Semi-automatic extraction` 2,264; `Photo-interpretation` 89
- `dmg_src_name`: `GeoEye-1` 919; `SPOT-6-7` 869; `WorldView-2` 550; `PlanetScope` 15

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr835/emsr835-observed-event/emsr835-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR835](../README.md).
- AOI outlines: `aoi_number` joins [emsr835-analysis-extent](../emsr835-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR835' selects these rows.
