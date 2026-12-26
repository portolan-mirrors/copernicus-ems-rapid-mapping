# emsr932-observed-event: agent guide

EMSR932, Wildfire in Huelva Province, Spain (Spain), activated 2026-09-15. AOIs: 01 Santa Barbara de Casa.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR932_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 20
- `product_type`: `GRA` 20
- `event_type`: `8-Wildfire` 20
- `obj_desc`: `Forest Fire` 20
- `notation`: `Burnt area` 20
- `det_method`: `Semi-automatic extraction` 20
- `dmg_src_name`: `Legion` 20

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr932/emsr932-observed-event/emsr932-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR932](../README.md).
- AOI outlines: `aoi_number` joins [emsr932-analysis-extent](../emsr932-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR932' selects these rows.
