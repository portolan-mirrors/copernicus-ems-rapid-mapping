# emsr730-observed-event: agent guide

EMSR730, Wildfire in Latas, Greece (Greece), activated 2024-06-22. AOIs: 01 Latas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR730_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `GRA` 1
- `event_type`: `8-Wildfire` 1
- `obj_desc`: `Forest Fire` 1
- `notation`: `Burnt area` 1
- `det_method`: `Photo-interpretation` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr730/emsr730-observed-event/emsr730-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR730](../README.md).
- AOI outlines: `aoi_number` joins [emsr730-analysis-extent](../emsr730-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR730' selects these rows.
