# emsr833-observed-event: agent guide

EMSR833, Wildfires in Western Greece region, Greece (Greece), activated 2025-08-12. AOIs: 01 Agios Stefanos, 02 Sichaina.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR833_AOI01_DEL_PRODUCT_v2.zip`, `EMSR833_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 598
- `product_type`: `DEL` 598
- `event_type`: `8-Wildfire` 598
- `obj_desc`: `Forest Fire` 598
- `notation`: `Burnt area` 598
- `det_method`: `Semi-automatic extraction` 598
- `dmg_src_name`: `WorldView-2` 465; `SPOT-6-7` 133

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr833/emsr833-observed-event/emsr833-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR833](../README.md).
- AOI outlines: `aoi_number` joins [emsr833-analysis-extent](../emsr833-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR833' selects these rows.
