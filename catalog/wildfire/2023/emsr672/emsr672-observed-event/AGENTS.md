# emsr672-observed-event: agent guide

EMSR672, Wildfire in Attica, Greece (Greece), activated 2023-07-17. AOIs: 01 Kouvaras.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR672_AOI01_DEL_PRODUCT_v1.zip`, `EMSR672_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 21
- `product_type`: `GRA` 12; `DEL` 9
- `event_type`: `8-Wildfire` 21
- `obj_desc`: `Forest Fire` 16; `Land fire: Brush, bush, Pasture` 5
- `notation`: `Burnt area` 21
- `det_method`: `Photo-interpretation` 21
- `dmg_src_name`: `Pleiades-1A-1B` 21

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr672/emsr672-observed-event/emsr672-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR672](../README.md).
- AOI outlines: `aoi_number` joins [emsr672-analysis-extent](../emsr672-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR672' selects these rows.
