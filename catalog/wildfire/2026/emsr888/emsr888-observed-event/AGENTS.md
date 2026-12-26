# emsr888-observed-event: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_DEL_MONIT01_v1.zip`, `EMSR888_AOI01_DEL_MONIT02_v1.zip`, `EMSR888_AOI01_DEL_PRODUCT_v1.zip`, `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 461; `observedEventP` 16; `observedEventL` 3
- `product_type`: `DEL` 297; `GRA` 183
- `event_type`: `8-Wildfire` 480
- `obj_desc`: `Forest Fire` 480
- `notation`: `Burnt area` 461; `Active Flames` 16; `Fire Fronts` 3
- `det_method`: `Semi-automatic extraction` 449; `Photo-interpretation` 31
- `dmg_src_name`: `Legion` 372; `WorldView-3` 83; `PlanetScope` 25

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-observed-event/emsr888-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- AOI outlines: `aoi_number` joins [emsr888-analysis-extent](../emsr888-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR888' selects these rows.
