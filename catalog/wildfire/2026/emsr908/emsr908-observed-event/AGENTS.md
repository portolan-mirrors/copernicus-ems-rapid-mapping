# emsr908-observed-event: agent guide

EMSR908, Wildfires in Castilla y Leon, Spain and Norte, Portugal (Spain, Portugal), activated 2026-07-30. AOIs: 01 Fermoselle.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR908_AOI01_FEP_PRODUCT_v2.zip`, `EMSR908_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,125; `observedEventP` 2; `observedEventL` 1
- `product_type`: `GRA` 1,124; `FEP` 4
- `event_type`: `8-Wildfire` 1,128
- `obj_desc`: `Land fire: Brush, bush, Pasture` 1,128
- `notation`: `Burnt area` 1,125; `Active Flames` 2; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 1,125; `Photo-interpretation` 3
- `dmg_src_name`: `SPOT-6-7` 1,124; `Sentinel-2` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-observed-event/emsr908-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR908](../README.md).
- AOI outlines: `aoi_number` joins [emsr908-analysis-extent](../emsr908-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR908' selects these rows.
