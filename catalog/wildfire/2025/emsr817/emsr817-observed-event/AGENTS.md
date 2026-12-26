# emsr817-observed-event: agent guide

EMSR817, Wildfires in Castilla y Leon Spain (Spain), activated 2025-07-24. AOIs: 01 Navaluenga.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR817_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 86
- `product_type`: `GRA` 86
- `event_type`: `8-Wildfire` 86
- `obj_desc`: `Forest Fire` 86
- `notation`: `Burnt area` 86
- `det_method`: `Photo-interpretation` 86
- `dmg_src_name`: `Pleiades-1A-1B` 86

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr817/emsr817-observed-event/emsr817-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR817](../README.md).
- AOI outlines: `aoi_number` joins [emsr817-analysis-extent](../emsr817-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR817' selects these rows.
