# emsr823-observed-event: agent guide

EMSR823, Wildfire in Crete Island, Greece (Greece), activated 2025-07-27. AOIs: 01 Strati.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR823_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10
- `product_type`: `DEL` 10
- `event_type`: `8-Wildfire` 10
- `obj_desc`: `Forest Fire` 10
- `notation`: `Burnt area` 10
- `det_method`: `Semi-automatic extraction` 10
- `dmg_src_name`: `Sentinel-2` 10

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr823/emsr823-observed-event/emsr823-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR823](../README.md).
- AOI outlines: `aoi_number` joins [emsr823-analysis-extent](../emsr823-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR823' selects these rows.
