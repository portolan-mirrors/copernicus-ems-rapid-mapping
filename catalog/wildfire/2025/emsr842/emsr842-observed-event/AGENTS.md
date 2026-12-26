# emsr842-observed-event: agent guide

EMSR842, Wildfire in Spain and Portugal (Spain), activated 2025-09-19. AOIs: 01 Zamora, 02 Pendilla de Arbas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR842_AOI01_GRA_PRODUCT_v1.zip`, `EMSR842_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 130
- `product_type`: `GRA` 130
- `event_type`: `8-Wildfire` 130
- `obj_desc`: `Forest Fire` 130
- `notation`: `Burnt area` 130
- `det_method`: `Semi-automatic extraction` 130
- `dmg_src_name`: `GeoSat-2` 90; `Pleiades-1A-1B` 40

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-observed-event/emsr842-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR842](../README.md).
- AOI outlines: `aoi_number` joins [emsr842-analysis-extent](../emsr842-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR842' selects these rows.
