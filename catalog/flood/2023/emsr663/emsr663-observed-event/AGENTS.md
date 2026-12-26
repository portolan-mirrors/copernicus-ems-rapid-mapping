# emsr663-observed-event: agent guide

EMSR663, Flood in Mozambique (Mozambique), activated 2023-05-15. AOIs: 01 Burnett.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR663_AOI01_GRA_PRODUCT_v4.zip`.

Rows by value:

- `source_layer`: `observedEventA` 355
- `product_type`: `GRA` 355
- `event_type`: `5-Flood` 355
- `obj_desc`: `Riverine flood` 355
- `notation`: `Flooded area` 261; `Flood trace` 94
- `det_method`: `Photo-interpretation` 355
- `dmg_src_name`: `Pleiades-1A-1B` 355

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-observed-event/emsr663-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR663](../README.md).
- AOI outlines: `aoi_number` joins [emsr663-analysis-extent](../emsr663-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR663' selects these rows.
