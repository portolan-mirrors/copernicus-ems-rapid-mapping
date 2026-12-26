# emsr729-observed-event: agent guide

EMSR729, Wildfire in Greece (Greece), activated 2024-06-19. AOIs: 01 Koropi.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR729_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10
- `product_type`: `GRA` 10
- `event_type`: `8-Wildfire` 10
- `obj_desc`: `Land fire: Brush, bush, Pasture` 10
- `notation`: `Burnt area` 10
- `det_method`: `Photo-interpretation` 10
- `dmg_src_name`: `WorldView-3` 10

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr729/emsr729-observed-event/emsr729-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR729](../README.md).
- AOI outlines: `aoi_number` joins [emsr729-analysis-extent](../emsr729-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR729' selects these rows.
