# emsr810-observed-event: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_DEL_MONIT01_v1.zip`, `EMSR810_AOI01_DEL_MONIT02_v1.zip`, `EMSR810_AOI01_DEL_PRODUCT_v1.zip`, `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 307; `observedEventP` 9
- `product_type`: `DEL` 277; `GRA` 39
- `event_type`: `8-Wildfire` 316
- `obj_desc`: `Land fire: Brush, bush, Pasture` 316
- `notation`: `Burnt area` 307; `Active Flames` 9
- `det_method`: `Semi-automatic extraction` 307; `Photo-interpretation` 9
- `dmg_src_name`: `Pleiades Neo` 150; `Pleiades-1A-1B` 89; `Legion` 77

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-observed-event/emsr810-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- AOI outlines: `aoi_number` joins [emsr810-analysis-extent](../emsr810-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR810' selects these rows.
