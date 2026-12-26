# emsr694-observed-event: agent guide

EMSR694, Flood in Spain (Spain), activated 2023-09-07. AOIs: 02 Calalberche, 03 El Alamo.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR694_AOI02_GRA_PRODUCT_v1.zip`, `EMSR694_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 270
- `product_type`: `GRA` 270
- `event_type`: `5-Flood` 270
- `obj_desc`: `Flash flood` 172; `Riverine flood` 98
- `notation`: `Flood trace` 224; `Flooded area` 46
- `det_method`: `Photo-interpretation` 270
- `dmg_src_name`: `Pleiades-1A-1B` 270

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-observed-event/emsr694-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR694](../README.md).
- AOI outlines: `aoi_number` joins [emsr694-analysis-extent](../emsr694-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR694' selects these rows.
