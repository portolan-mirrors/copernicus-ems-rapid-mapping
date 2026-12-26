# emsr747-observed-event: agent guide

EMSR747, Wildfire in Central Macedonia region, Greece (Greece), activated 2024-08-14. AOIs: 01 Serres.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR747_AOI01_DEL_MONIT01_v1.zip`, `EMSR747_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 228; `observedEventP` 9
- `product_type`: `DEL` 237
- `event_type`: `8-Wildfire` 237
- `obj_desc`: `Forest Fire` 237
- `notation`: `Burnt area` 228; `Active Flames` 9
- `det_method`: `Semi-automatic extraction` 228; `Photo-interpretation` 9
- `dmg_src_name`: `Pleiades-1A-1B` 123; `GeoEye-1` 114

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr747/emsr747-observed-event/emsr747-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR747](../README.md).
- AOI outlines: `aoi_number` joins [emsr747-analysis-extent](../emsr747-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR747' selects these rows.
