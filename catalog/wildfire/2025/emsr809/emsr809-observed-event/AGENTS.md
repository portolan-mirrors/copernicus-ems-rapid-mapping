# emsr809-observed-event: agent guide

EMSR809, Wildfire in Crete, Greece (Greece), activated 2025-07-03. AOIs: 01 Agia Fotia.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR809_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 462
- `product_type`: `DEL` 462
- `event_type`: `8-Wildfire` 462
- `obj_desc`: `Forest Fire` 462
- `notation`: `Burnt area` 462
- `det_method`: `Semi-automatic extraction` 462
- `dmg_src_name`: `WorldView-3` 462

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr809/emsr809-observed-event/emsr809-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR809](../README.md).
- AOI outlines: `aoi_number` joins [emsr809-analysis-extent](../emsr809-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR809' selects these rows.
