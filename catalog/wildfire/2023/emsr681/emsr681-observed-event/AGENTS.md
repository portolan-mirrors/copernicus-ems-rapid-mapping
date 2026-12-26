# emsr681-observed-event: agent guide

EMSR681, Wildfire in Portugal (Portugal), activated 2023-08-05. AOIs: 01 Carrascal.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR681_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2
- `product_type`: `DEL` 2
- `event_type`: `8-Wildfire` 2
- `obj_desc`: `Forest Fire` 2
- `notation`: `Burnt area` 2
- `det_method`: `Photo-interpretation` 2
- `dmg_src_name`: `SPOT-6-7` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr681/emsr681-observed-event/emsr681-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR681](../README.md).
- AOI outlines: `aoi_number` joins [emsr681-analysis-extent](../emsr681-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR681' selects these rows.
