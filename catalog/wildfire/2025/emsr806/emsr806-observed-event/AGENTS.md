# emsr806-observed-event: agent guide

EMSR806, Wildfires on Chios Island Greece (Greece), activated 2025-06-22. AOIs: 01 Chios, 02 Leptopoda.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR806_AOI01_DEL_MONIT01_v1.zip`, `EMSR806_AOI01_DEL_MONIT02_v1.zip`, `EMSR806_AOI01_DEL_PRODUCT_v1.zip`, `EMSR806_AOI01_FEP_PRODUCT_v1.zip`, `EMSR806_AOI02_DEL_MONIT01_v1.zip`, `EMSR806_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,234; `observedEventP` 65; `observedEventL` 19
- `product_type`: `DEL` 1,316; `FEP` 2
- `event_type`: `8-Wildfire` 1,318
- `obj_desc`: `Forest Fire` 1,318
- `notation`: `Burnt area` 1,234; `Active Flames` 65; `Fire Fronts` 19
- `det_method`: `Semi-automatic extraction` 1,232; `Photo-interpretation` 86
- `dmg_src_name`: `SPOT-6-7` 651; `Pleiades-1A-1B` 637; `Legion` 20; `Sentinel-2` 10

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr806/emsr806-observed-event/emsr806-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR806](../README.md).
- AOI outlines: `aoi_number` joins [emsr806-analysis-extent](../emsr806-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR806' selects these rows.
