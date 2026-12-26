# emsr885-observed-event: agent guide

EMSR885, Wildfire in Aragon, Spain (Spain), activated 2026-06-25. AOIs: 01 San Esteban de Litera.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR885_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 853
- `product_type`: `GRA` 853
- `event_type`: `8-Wildfire` 853
- `obj_desc`: `Forest Fire` 853
- `notation`: `Burnt area` 853
- `det_method`: `Semi-automatic extraction` 853
- `dmg_src_name`: `Legion` 853

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr885/emsr885-observed-event/emsr885-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR885](../README.md).
- AOI outlines: `aoi_number` joins [emsr885-analysis-extent](../emsr885-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR885' selects these rows.
