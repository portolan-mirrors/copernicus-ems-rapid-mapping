# emsr878-observed-event: agent guide

EMSR878, Wildfire in Mazovia, Poland (Poland), activated 2026-05-28. AOIs: 01 Miedzyles.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR878_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 8
- `product_type`: `DEL` 8
- `event_type`: `8-Wildfire` 8
- `obj_desc`: `Forest Fire` 8
- `notation`: `Burnt area` 8
- `det_method`: `Photo-interpretation` 8
- `dmg_src_name`: `GeoSat-2` 8

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr878/emsr878-observed-event/emsr878-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR878](../README.md).
- AOI outlines: `aoi_number` joins [emsr878-analysis-extent](../emsr878-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR878' selects these rows.
