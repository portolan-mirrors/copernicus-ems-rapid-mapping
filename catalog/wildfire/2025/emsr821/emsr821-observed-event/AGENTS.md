# emsr821-observed-event: agent guide

EMSR821, Wildfire in Peloponnese, Greece (Greece), activated 2025-07-26. AOIs: 01 Aetos.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR821_AOI01_DEL_MONIT01_v1.zip`, `EMSR821_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 84; `previousObservedEventA` 9; `observedEventP` 1
- `product_type`: `DEL` 94
- `event_type`: `8-Wildfire` 94
- `obj_desc`: `Forest Fire` 94
- `notation`: `Burnt area` 84; `Previous burnt area` 9; `Active Flames` 1
- `det_method`: `Semi-automatic extraction` 93; `Photo-interpretation` 1
- `dmg_src_name`: `WorldView-2` 49; `GeoEye-1` 36; `Sentinel-2` 9

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr821/emsr821-observed-event/emsr821-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR821](../README.md).
- AOI outlines: `aoi_number` joins [emsr821-analysis-extent](../emsr821-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR821' selects these rows.
