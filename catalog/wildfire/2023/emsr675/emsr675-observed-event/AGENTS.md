# emsr675-observed-event: agent guide

EMSR675, Wildfire on Rhodes island, Greece (Greece), activated 2023-07-19. AOIs: 01 Salakos.

Layers `observedEventP`, `observedEventL`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR675_AOI01_DEL_MONIT01_v2.zip`, `EMSR675_AOI01_DEL_MONIT02_v1.zip`, `EMSR675_AOI01_DEL_MONIT03_v1.zip`, `EMSR675_AOI01_DEL_MONIT04_v1.zip`, `EMSR675_AOI01_DEL_MONIT05_v1.zip`, `EMSR675_AOI01_DEL_MONIT06_v1.zip`, `EMSR675_AOI01_DEL_MONIT07_v1.zip`, `EMSR675_AOI01_DEL_MONIT08_v1.zip`, `EMSR675_AOI01_DEL_PRODUCT_v3.zip`, `EMSR675_AOI01_FEP_PRODUCT_v1.zip`, `EMSR675_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventP` 218; `observedEventL` 46; `observedEventA` 43
- `product_type`: `DEL` 291; `GRA` 15; `FEP` 1
- `event_type`: `8-Wildfire` 307
- `obj_desc`: `Forest Fire` 307
- `notation`: `Active Flames` 218; `Fire Fronts` 46; `Burnt area` 43
- `det_method`: `Photo-interpretation` 307
- `dmg_src_name`: `GeoEye-1` 120; `WorldView-2` 79; `WorldView-3` 57; `Pleiades-1A-1B` 27; `SPOT-6-7` 23; `Sentinel-3` 1

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-observed-event/emsr675-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR675](../README.md).
- AOI outlines: `aoi_number` joins [emsr675-analysis-extent](../emsr675-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR675' selects these rows.
