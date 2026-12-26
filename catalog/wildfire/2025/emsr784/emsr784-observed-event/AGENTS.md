# emsr784-observed-event: agent guide

EMSR784, Wildfire in New Caledonia, France (France), activated 2025-01-08. AOIs: 01 Prony.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR784_AOI01_DEL_MONIT01_v2.zip`, `EMSR784_AOI01_DEL_MONIT02_v2.zip`, `EMSR784_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 122; `previousObservedEventA` 12
- `product_type`: `DEL` 134
- `event_type`: `8-Wildfire` 134
- `obj_desc`: `Forest Fire` 134
- `notation`: `Burnt area` 122; `Previous burnt area` 12
- `det_method`: `Semi-automatic extraction` 134
- `dmg_src_name`: `SPOT-6-7` 69; `PlanetScope` 38; `Pleiades-1A-1B` 27

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr784/emsr784-observed-event/emsr784-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR784](../README.md).
- AOI outlines: `aoi_number` joins [emsr784-analysis-extent](../emsr784-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR784' selects these rows.
