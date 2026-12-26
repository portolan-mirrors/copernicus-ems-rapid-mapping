# emsr745-observed-event: agent guide

EMSR745, Wildfire in Crete, Greece (Greece), activated 2024-08-08. AOIs: 01 Agia Paraskevi.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR745_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 19
- `product_type`: `DEL` 19
- `event_type`: `8-Wildfire` 19
- `obj_desc`: `Forest Fire` 19
- `notation`: `Burnt area` 19
- `det_method`: `Photo-interpretation` 19
- `dmg_src_name`: `WorldView-3` 19

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr745/emsr745-observed-event/emsr745-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR745](../README.md).
- AOI outlines: `aoi_number` joins [emsr745-analysis-extent](../emsr745-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR745' selects these rows.
