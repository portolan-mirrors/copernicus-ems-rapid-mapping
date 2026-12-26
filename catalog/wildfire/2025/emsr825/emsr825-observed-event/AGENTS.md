# emsr825-observed-event: agent guide

EMSR825, Wildfire in Central Macedonia, Greece (Greece), activated 2025-07-30. AOIs: 01 Assiros.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR825_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 48
- `product_type`: `DEL` 48
- `event_type`: `8-Wildfire` 48
- `obj_desc`: `Forest Fire` 48
- `notation`: `Burnt area` 48
- `det_method`: `Semi-automatic extraction` 48
- `dmg_src_name`: `SPOT-6-7` 48

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr825/emsr825-observed-event/emsr825-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR825](../README.md).
- AOI outlines: `aoi_number` joins [emsr825-analysis-extent](../emsr825-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR825' selects these rows.
