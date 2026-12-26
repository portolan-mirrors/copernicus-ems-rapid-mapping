# emsr780-observed-event: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 08 Dembeni.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 247
- `product_type`: `GRA` 247
- `event_type`: `5-Flood` 247
- `obj_desc`: `Flash flood` 247
- `notation`: `Flood trace` 247
- `det_method`: `Photo-interpretation` 247
- `dmg_src_name`: `Pleiades-1A-1B` 135; `Pleiades Neo` 112

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-observed-event/emsr780-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- AOI outlines: `aoi_number` joins [emsr780-analysis-extent](../emsr780-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR780' selects these rows.
