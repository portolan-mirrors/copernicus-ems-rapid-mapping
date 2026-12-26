# emsr815-observed-event: agent guide

EMSR815, Wildfire in Peloponnese, Greece (Greece), activated 2025-07-22. AOIs: 01 Kastania.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR815_AOI01_DEL_MONIT01_v1.zip`, `EMSR815_AOI01_DEL_MONIT02_v1.zip`, `EMSR815_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 196; `observedEventP` 4
- `product_type`: `DEL` 200
- `event_type`: `8-Wildfire` 200
- `obj_desc`: `Forest Fire` 200
- `notation`: `Burnt area` 196; `Active Flames` 4
- `det_method`: `Semi-automatic extraction` 196; `Photo-interpretation` 4
- `dmg_src_name`: `SPOT-6-7` 69; `Pleiades-1A-1B` 67; `WorldView-3` 64

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr815/emsr815-observed-event/emsr815-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR815](../README.md).
- AOI outlines: `aoi_number` joins [emsr815-analysis-extent](../emsr815-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR815' selects these rows.
