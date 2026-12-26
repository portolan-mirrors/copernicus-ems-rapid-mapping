# emsr717-observed-event: agent guide

EMSR717, Wildfires in Mexico (Mexico), activated 2024-04-06. AOIs: 01 Benito Juarez, 02 La Ciruela.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR717_AOI01_DEL_MONIT01_v2.zip`, `EMSR717_AOI01_DEL_MONIT02_v1.zip`, `EMSR717_AOI01_DEL_MONIT03_v1.zip`, `EMSR717_AOI01_DEL_MONIT04_v1.zip`, `EMSR717_AOI01_DEL_MONIT05_v1.zip`, `EMSR717_AOI01_DEL_MONIT06_v1.zip`, `EMSR717_AOI01_DEL_MONIT07_v2.zip`, `EMSR717_AOI01_DEL_MONIT08_v1.zip`, `EMSR717_AOI01_DEL_MONIT09_v1.zip`, `EMSR717_AOI01_DEL_PRODUCT_v2.zip`, `EMSR717_AOI01_GRA_PRODUCT_v1.zip`, `EMSR717_AOI02_DEL_MONIT01_v2.zip`, `EMSR717_AOI02_DEL_MONIT02_v1.zip`, `EMSR717_AOI02_DEL_MONIT03_v1.zip`, `EMSR717_AOI02_DEL_MONIT04_v1.zip`, `EMSR717_AOI02_DEL_MONIT05_v1.zip`, `EMSR717_AOI02_DEL_MONIT06_v1.zip`, `EMSR717_AOI02_DEL_MONIT07_v1.zip`, `EMSR717_AOI02_DEL_MONIT08_v1.zip`, `EMSR717_AOI02_DEL_MONIT09_v1.zip`, `EMSR717_AOI02_DEL_MONIT10_v2.zip`, `EMSR717_AOI02_DEL_PRODUCT_v2.zip`, `EMSR717_AOI02_FEP_PRODUCT_v1.zip`, `EMSR717_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,336; `observedEventP` 425; `observedEventL` 64
- `product_type`: `DEL` 1,677; `GRA` 146; `FEP` 2
- `event_type`: `8-Wildfire` 1,825
- `obj_desc`: `Forest Fire` 1,825
- `notation`: `Burnt area` 1,336; `Active Flames` 425; `Fire Fronts` 64
- `det_method`: `Photo-interpretation` 1,214; `Semi-automatic extraction` 611
- `dmg_src_name`: `GeoEye-1` 413; `WorldView-2` 370; `Pleiades-1A-1B` 336; `Pleiades Neo` 321; `SPOT-6-7` 145; `Sentinel-2` 123; `WorldView-3` 115; `Sentinel-3` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-observed-event/emsr717-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR717](../README.md).
- AOI outlines: `aoi_number` joins [emsr717-analysis-extent](../emsr717-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR717' selects these rows.
