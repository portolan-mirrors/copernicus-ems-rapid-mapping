# emsr820-observed-event: agent guide

EMSR820, Wildfire in East Attica, Greece (Greece), activated 2025-07-26. AOIs: 01 Krioneri.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR820_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 133
- `product_type`: `DEL` 133
- `event_type`: `8-Wildfire` 133
- `obj_desc`: `Forest Fire` 133
- `notation`: `Burnt area` 133
- `det_method`: `Photo-interpretation` 133
- `dmg_src_name`: `WorldView-2` 133

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr820/emsr820-observed-event/emsr820-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR820](../README.md).
- AOI outlines: `aoi_number` joins [emsr820-analysis-extent](../emsr820-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR820' selects these rows.
