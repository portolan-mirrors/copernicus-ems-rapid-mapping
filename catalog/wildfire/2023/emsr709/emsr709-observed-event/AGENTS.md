# emsr709-observed-event: agent guide

EMSR709, Wildfires in Bolivia (Bolivia), activated 2023-11-21. AOIs: 01 Pilón Lajas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR709_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 761
- `product_type`: `DEL` 761
- `event_type`: `8-Wildfire` 761
- `obj_desc`: `Land fire: Brush, bush, Pasture` 761
- `notation`: `Burnt area` 761
- `det_method`: `Semi-automatic extraction` 761
- `dmg_src_name`: `SPOT-6-7` 761

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr709/emsr709-observed-event/emsr709-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR709](../README.md).
- AOI outlines: `aoi_number` joins [emsr709-analysis-extent](../emsr709-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR709' selects these rows.
