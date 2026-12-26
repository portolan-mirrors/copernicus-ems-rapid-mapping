# emsr900-observed-event: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 01 Brieva, 02 Villa del Prado, 03 La Atalaya, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI01_DEL_PRODUCT_v1.zip`, `EMSR900_AOI01_FEP_PRODUCT_v1.zip`, `EMSR900_AOI01_GRA_PRODUCT_v1.zip`, `EMSR900_AOI02_DEL_MONIT01_v1.zip`, `EMSR900_AOI02_DEL_MONIT02_v1.zip`, `EMSR900_AOI02_DEL_PRODUCT_v1.zip`, `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI03_DEL_MONIT01_v2.zip`, `EMSR900_AOI03_DEL_MONIT02_v1.zip`, `EMSR900_AOI03_DEL_MONIT03_v1.zip`, `EMSR900_AOI03_DEL_MONIT04_v1.zip`, `EMSR900_AOI03_DEL_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_MONIT01_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI05_GRA_PRODUCT_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 49,951; `observedEventP` 43; `observedEventL` 16
- `product_type`: `DEL` 39,127; `GRA` 9,983; `FEP` 900
- `event_type`: `8-Wildfire` 50,010
- `obj_desc`: `Forest Fire` 50,010
- `notation`: `Burnt area` 49,951; `Active Flames` 43; `Fire Fronts` 16
- `det_method`: `Semi-automatic extraction` 49,052; `Photo-interpretation` 958
- `dmg_src_name`: `WorldView-2` 25,328; `SPOT-6-7` 8,109; `Legion` 7,402; `Sentinel-2` 6,376; `Pleiades-1A-1B` 2,581; `WorldView-3` 214

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-observed-event/emsr900-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- AOI outlines: `aoi_number` joins [emsr900-analysis-extent](../emsr900-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR900' selects these rows.
