# emsr893-observed-event: agent guide

EMSR893, Wildfire in Island of Korcula, Croatia (Croatia), activated 2026-07-11. AOIs: 01 Korcula.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR893_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 126
- `product_type`: `GRA` 126
- `event_type`: `8-Wildfire` 126
- `obj_desc`: `Land fire: Brush, bush, Pasture` 126
- `notation`: `Burnt area` 126
- `det_method`: `Semi-automatic extraction` 126
- `dmg_src_name`: `Legion` 126

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr893/emsr893-observed-event/emsr893-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR893](../README.md).
- AOI outlines: `aoi_number` joins [emsr893-analysis-extent](../emsr893-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR893' selects these rows.
