# emsr748-observed-event: agent guide

EMSR748, Wildfire in Central Madeira, Portugal (Portugal), activated 2024-08-18. AOIs: 01 Central Madeira.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR748_AOI01_DEL_MONIT01_v1.zip`, `EMSR748_AOI01_DEL_MONIT02_v1.zip`, `EMSR748_AOI01_DEL_MONIT03_v1.zip`, `EMSR748_AOI01_DEL_MONIT04_v1.zip`, `EMSR748_AOI01_DEL_MONIT05_v1.zip`, `EMSR748_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 87; `observedEventP` 71; `observedEventL` 11
- `product_type`: `DEL` 169
- `event_type`: `8-Wildfire` 169
- `obj_desc`: `Forest Fire` 169
- `notation`: `Burnt area` 87; `Active Flames` 71; `Fire Fronts` 11
- `det_method`: `Semi-automatic extraction` 101; `Photo-interpretation` 68
- `dmg_src_name`: `WorldView-3` 80; `Pleiades-1A-1B` 62; `GeoEye-1` 27

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr748/emsr748-observed-event/emsr748-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR748](../README.md).
- AOI outlines: `aoi_number` joins [emsr748-analysis-extent](../emsr748-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR748' selects these rows.
