# emsr736-observed-event: agent guide

EMSR736, Wildfire in Gjirokastra and Vlora, Albania (Albania), activated 2024-07-10. AOIs: 01 Frashtan.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR736_AOI01_DEL_MONIT01_v1.zip`, `EMSR736_AOI01_DEL_MONIT02_v3.zip`, `EMSR736_AOI01_DEL_PRODUCT_v2.zip`, `EMSR736_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 137; `observedEventP` 92; `observedEventL` 31
- `product_type`: `DEL` 195; `GRA` 65
- `event_type`: `8-Wildfire` 260
- `obj_desc`: `Forest Fire` 260
- `notation`: `Burnt area` 137; `Active Flames` 92; `Fire Fronts` 31
- `det_method`: `Photo-interpretation` 131; `Semi-automatic extraction` 129
- `dmg_src_name`: `Sentinel-2` 91; `Pleiades-1A-1B` 71; `SPOT-6-7` 65; `WorldView-2` 33

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-observed-event/emsr736-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR736](../README.md).
- AOI outlines: `aoi_number` joins [emsr736-analysis-extent](../emsr736-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR736' selects these rows.
