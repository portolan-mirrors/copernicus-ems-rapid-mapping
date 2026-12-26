# emsr819-observed-event: agent guide

EMSR819, Wildfire in Evia Island, Greece (Greece), activated 2025-07-26. AOIs: 01 Pissonas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR819_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 7
- `product_type`: `DEL` 7
- `event_type`: `8-Wildfire` 7
- `obj_desc`: `Forest Fire` 7
- `notation`: `Burnt area` 7
- `det_method`: `Semi-automatic extraction` 7
- `dmg_src_name`: `WorldView-2` 7

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr819/emsr819-observed-event/emsr819-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR819](../README.md).
- AOI outlines: `aoi_number` joins [emsr819-analysis-extent](../emsr819-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR819' selects these rows.
