# emsr818-observed-event: agent guide

EMSR818, Wildfire in Kythira Island, Greece (Greece), activated 2025-07-26. AOIs: 01 Kythira.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR818_AOI01_DEL_MONIT01_v1.zip`, `EMSR818_AOI01_DEL_MONIT02_v1.zip`, `EMSR818_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 241; `previousObservedEventA` 6; `observedEventP` 2; `observedEventL` 1
- `product_type`: `DEL` 250
- `event_type`: `8-Wildfire` 250
- `obj_desc`: `Forest Fire` 250
- `notation`: `Burnt area` 241; `Previous burnt area` 6; `Active Flames` 2; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 248; `Photo-interpretation` 2
- `dmg_src_name`: `WorldView-2` 183; `SPOT-6-7` 61; `Sentinel-2` 6

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr818/emsr818-observed-event/emsr818-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR818](../README.md).
- AOI outlines: `aoi_number` joins [emsr818-analysis-extent](../emsr818-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR818' selects these rows.
