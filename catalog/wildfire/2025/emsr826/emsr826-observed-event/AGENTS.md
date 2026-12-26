# emsr826-observed-event: agent guide

EMSR826, Wildfire in Spain (Spain), activated 2025-08-08. AOIs: 01 El Arenal.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR826_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 338
- `product_type`: `GRA` 338
- `event_type`: `8-Wildfire` 338
- `obj_desc`: `Forest Fire` 338
- `notation`: `Burnt area` 338
- `det_method`: `Semi-automatic extraction` 338
- `dmg_src_name`: `Pleiades-1A-1B` 338

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr826/emsr826-observed-event/emsr826-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR826](../README.md).
- AOI outlines: `aoi_number` joins [emsr826-analysis-extent](../emsr826-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR826' selects these rows.
