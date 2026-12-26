# emsr746-observed-event: agent guide

EMSR746, Wildfire in Attica region, Greece (Greece), activated 2024-08-12. AOIs: 01 Varnavas.

Layers `observedEventP`, `observedEventA`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR746_AOI01_DEL_MONIT01_v1.zip`, `EMSR746_AOI01_DEL_MONIT02_v1.zip`, `EMSR746_AOI01_DEL_PRODUCT_v1.zip`, `EMSR746_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventP` 173; `observedEventA` 163; `observedEventL` 21; `previousObservedEventA` 4
- `product_type`: `DEL` 320; `GRA` 41
- `event_type`: `8-Wildfire` 361
- `obj_desc`: `Land fire: Brush, bush, Pasture` 361
- `notation`: `Active Flames` 173; `Burnt area` 163; `Fire Fronts` 21; `Previous burnt area` 4
- `det_method`: `Semi-automatic extraction` 235; `Photo-interpretation` 126
- `dmg_src_name`: `Sentinel-2` 239; `WorldView-2` 82; `GeoEye-1` 40

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-observed-event/emsr746-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR746](../README.md).
- AOI outlines: `aoi_number` joins [emsr746-analysis-extent](../emsr746-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR746' selects these rows.
