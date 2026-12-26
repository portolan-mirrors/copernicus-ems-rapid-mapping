# emsr678-observed-event: agent guide

EMSR678, Wildfire in Euboea Prefecture, Greece (Greece), activated 2023-07-24. AOIs: 01 Karistos.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR678_AOI01_DEL_PRODUCT_v1.zip`, `EMSR678_AOI01_FEP_PRODUCT_v2.zip`, `EMSR678_AOI01_GRA_MONIT01_v1.zip`, `EMSR678_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 15; `observedEventP` 2; `observedEventL` 1
- `product_type`: `GRA` 8; `DEL` 7; `FEP` 3
- `event_type`: `8-Wildfire` 18
- `obj_desc`: `Forest Fire` 18
- `notation`: `Burnt area` 15; `Active Flames` 2; `Fire Fronts` 1
- `det_method`: `Photo-interpretation` 18
- `dmg_src_name`: `Pleiades-1A-1B` 15; `Sentinel-3` 3

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr678/emsr678-observed-event/emsr678-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR678](../README.md).
- AOI outlines: `aoi_number` joins [emsr678-analysis-extent](../emsr678-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR678' selects these rows.
