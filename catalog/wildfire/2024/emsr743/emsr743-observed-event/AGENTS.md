# emsr743-observed-event: agent guide

EMSR743, Wildfire in Central Greece, Greece (Greece), activated 2024-07-30. AOIs: 01 Petries.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR743_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 4
- `product_type`: `GRA` 4
- `event_type`: `8-Wildfire` 4
- `obj_desc`: `Land fire: Brush, bush, Pasture` 4
- `notation`: `Burnt area` 4
- `det_method`: `Semi-automatic extraction` 4
- `dmg_src_name`: `GeoEye-1` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-observed-event/emsr743-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR743](../README.md).
- AOI outlines: `aoi_number` joins [emsr743-analysis-extent](../emsr743-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR743' selects these rows.
