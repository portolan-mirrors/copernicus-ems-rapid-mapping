# emsr740-observed-event: agent guide

EMSR740, Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Bulgaria), activated 2024-07-24. AOIs: 01 Slavyanka Mountain, 02 Karpelevo.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR740_AOI01_DEL_MONIT01_v1.zip`, `EMSR740_AOI01_DEL_MONIT02_v1.zip`, `EMSR740_AOI01_DEL_MONIT03_v1.zip`, `EMSR740_AOI01_DEL_MONIT04_v1.zip`, `EMSR740_AOI01_DEL_MONIT05_v1.zip`, `EMSR740_AOI01_DEL_MONIT06_v1.zip`, `EMSR740_AOI01_DEL_MONIT07_v1.zip`, `EMSR740_AOI01_DEL_MONIT08_v1.zip`, `EMSR740_AOI01_DEL_MONIT09_v1.zip`, `EMSR740_AOI01_DEL_MONIT10_v1.zip`, `EMSR740_AOI01_DEL_MONIT11_v1.zip`, `EMSR740_AOI01_DEL_MONIT12_v2.zip`, `EMSR740_AOI01_DEL_MONIT13_v1.zip`, `EMSR740_AOI01_DEL_MONIT14_v1.zip`, `EMSR740_AOI01_DEL_MONIT15_v1.zip`, `EMSR740_AOI01_DEL_MONIT16_v1.zip`, `EMSR740_AOI01_DEL_PRODUCT_v1.zip`, `EMSR740_AOI02_DEL_MONIT01_v1.zip`, `EMSR740_AOI02_DEL_MONIT02_v1.zip`, `EMSR740_AOI02_DEL_PRODUCT_v1.zip`, `EMSR740_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 216; `observedEventP` 169; `observedEventL` 14
- `product_type`: `DEL` 383; `GRA` 16
- `event_type`: `8-Wildfire` 399
- `obj_desc`: `Forest Fire` 399
- `notation`: `Burnt area` 216; `Active Flames` 169; `Fire Fronts` 14
- `det_method`: `Photo-interpretation` 338; `Semi-automatic extraction` 61
- `dmg_src_name`: `Pleiades-1A-1B` 118; `WorldView-2` 112; `GeoEye-1` 74; `Sentinel-2` 48; `SPOT-6-7` 34; `WorldView-3` 13

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-observed-event/emsr740-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR740](../README.md).
- AOI outlines: `aoi_number` joins [emsr740-analysis-extent](../emsr740-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR740' selects these rows.
