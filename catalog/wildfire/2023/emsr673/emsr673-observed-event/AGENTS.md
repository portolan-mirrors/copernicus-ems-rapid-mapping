# emsr673-observed-event: agent guide

EMSR673, Wildfire in western Attica, Greece (Greece), activated 2023-07-18. AOIs: 01 Panakto.

Layers `observedEventP`, `observedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR673_AOI01_DEL_MONIT01_v1.zip`, `EMSR673_AOI01_DEL_PRODUCT_v1.zip`, `EMSR673_AOI01_FEP_PRODUCT_v1.zip`, `EMSR673_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventP` 64; `observedEventA` 15; `observedEventL` 6
- `product_type`: `DEL` 73; `GRA` 11; `FEP` 1
- `event_type`: `8-Wildfire` 85
- `obj_desc`: `Forest Fire` 85
- `notation`: `Active Flames` 64; `Burnt area` 15; `Fire Fronts` 6
- `det_method`: `Photo-interpretation` 85
- `dmg_src_name`: `Pleiades-1A-1B` 73; `WorldView-2` 11; `Sentinel-3` 1

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-observed-event/emsr673-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR673](../README.md).
- AOI outlines: `aoi_number` joins [emsr673-analysis-extent](../emsr673-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR673' selects these rows.
