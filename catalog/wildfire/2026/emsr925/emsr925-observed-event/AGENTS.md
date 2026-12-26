# emsr925-observed-event: agent guide

EMSR925, Wildfire in Segorbe, Spain (Spain), activated 2026-08-21. AOIs: 01 Gátova.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR925_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5
- `product_type`: `GRA` 5
- `event_type`: `8-Wildfire` 5
- `obj_desc`: `Forest Fire` 5
- `notation`: `Burnt area` 5
- `det_method`: `Semi-automatic extraction` 5
- `dmg_src_name`: `GeoSat-2` 5

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-observed-event/emsr925-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR925](../README.md).
- AOI outlines: `aoi_number` joins [emsr925-analysis-extent](../emsr925-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR925' selects these rows.
