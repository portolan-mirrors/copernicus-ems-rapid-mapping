# emsr689-observed-event: agent guide

EMSR689, Wildfire in Rodopi, Greece (Greece), activated 2023-08-22. AOIs: 01 Sostis, 02 Gratini.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR689_AOI01_DEL_MONIT01_v1.zip`, `EMSR689_AOI01_DEL_MONIT02_v1.zip`, `EMSR689_AOI01_DEL_MONIT03_v1.zip`, `EMSR689_AOI01_DEL_MONIT04_v1.zip`, `EMSR689_AOI01_DEL_MONIT05_v3.zip`, `EMSR689_AOI01_DEL_PRODUCT_v1.zip`, `EMSR689_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 383; `observedEventP` 21; `observedEventL` 3
- `product_type`: `DEL` 407
- `event_type`: `8-Wildfire` 407
- `obj_desc`: `Forest Fire` 407
- `notation`: `Burnt area` 383; `Active Flames` 21; `Fire Fronts` 3
- `det_method`: `Photo-interpretation` 407
- `dmg_src_name`: `GeoEye-1` 165; `WorldView-2` 96; `WorldView-3` 92; `Pleiades-1A-1B` 52; `Sentinel-2` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr689/emsr689-observed-event/emsr689-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR689](../README.md).
- AOI outlines: `aoi_number` joins [emsr689-analysis-extent](../emsr689-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR689' selects these rows.
