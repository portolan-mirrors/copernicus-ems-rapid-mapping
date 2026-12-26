# emsr812-observed-event: agent guide

EMSR812, Wildfire in Pauls, Spain (Spain), activated 2025-07-08. AOIs: 01 Pauls.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR812_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 434
- `product_type`: `GRA` 434
- `event_type`: `8-Wildfire` 434
- `obj_desc`: `Forest Fire` 434
- `notation`: `Burnt area` 434
- `det_method`: `Semi-automatic extraction` 434
- `dmg_src_name`: `Pleiades-1A-1B` 434

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr812/emsr812-observed-event/emsr812-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR812](../README.md).
- AOI outlines: `aoi_number` joins [emsr812-analysis-extent](../emsr812-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR812' selects these rows.
