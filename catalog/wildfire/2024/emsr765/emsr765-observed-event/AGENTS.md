# emsr765-observed-event: agent guide

EMSR765, Wildfire in Bolivia (Bolivia), activated 2024-09-23. AOIs: 01 El Macho, 02 El Presto, 03 El Peleador, 04 La Madre, 05 Perro Cansado, 06 Puente de San Pablo, 07 Baures, 08 El Carmen, 09 Loreto, 10 Ascensión de Guarayos, 11 Los Limos, 12 Masicuri, 13 San Matias, 14 San Rafael.

Layers `observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR765_AOI01_DEL_MONIT01_v1.zip`, `EMSR765_AOI01_DEL_MONIT02_v1.zip`, `EMSR765_AOI01_DEL_MONIT03_v1.zip`, `EMSR765_AOI01_DEL_PRODUCT_v2.zip`, `EMSR765_AOI02_DEL_MONIT01_v2.zip`, `EMSR765_AOI02_DEL_MONIT02_v1.zip`, `EMSR765_AOI02_DEL_MONIT03_v1.zip`, `EMSR765_AOI02_DEL_PRODUCT_v1.zip`, `EMSR765_AOI03_DEL_MONIT01_v1.zip`, `EMSR765_AOI03_DEL_MONIT02_v1.zip`, `EMSR765_AOI03_DEL_MONIT03_v1.zip`, `EMSR765_AOI03_DEL_MONIT04_v1.zip`, `EMSR765_AOI03_DEL_PRODUCT_v1.zip`, `EMSR765_AOI04_DEL_MONIT01_v1.zip`, `EMSR765_AOI04_DEL_MONIT02_v1.zip`, `EMSR765_AOI04_DEL_MONIT03_v1.zip`, `EMSR765_AOI04_DEL_PRODUCT_v1.zip`, `EMSR765_AOI05_DEL_MONIT01_v2.zip`, `EMSR765_AOI05_DEL_MONIT02_v1.zip`, `EMSR765_AOI05_DEL_MONIT03_v2.zip`, `EMSR765_AOI05_DEL_PRODUCT_v2.zip`, `EMSR765_AOI06_DEL_MONIT01_v1.zip`, `EMSR765_AOI06_DEL_PRODUCT_v2.zip`, `EMSR765_AOI07_DEL_MONIT01_v1.zip`, `EMSR765_AOI07_DEL_MONIT02_v1.zip`, `EMSR765_AOI07_DEL_PRODUCT_v2.zip`, `EMSR765_AOI08_DEL_MONIT01_v1.zip`, `EMSR765_AOI08_DEL_MONIT02_v1.zip`, `EMSR765_AOI08_DEL_PRODUCT_v2.zip`, `EMSR765_AOI09_DEL_MONIT01_v1.zip`, `EMSR765_AOI09_DEL_MONIT02_v2.zip`, `EMSR765_AOI09_DEL_PRODUCT_v2.zip`, `EMSR765_AOI10_DEL_MONIT01_v1.zip`, `EMSR765_AOI10_DEL_MONIT02_v1.zip`, `EMSR765_AOI10_DEL_PRODUCT_v2.zip`, `EMSR765_AOI11_DEL_MONIT01_v1.zip`, `EMSR765_AOI11_DEL_PRODUCT_v1.zip`, `EMSR765_AOI12_DEL_PRODUCT_v1.zip`, `EMSR765_AOI13_DEL_PRODUCT_v1.zip`, `EMSR765_AOI14_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 101,893; `observedEventP` 13,478; `previousObservedEventA` 5,285; `observedEventL` 1,782
- `product_type`: `DEL` 122,438
- `event_type`: `8-Wildfire` 122,438
- `obj_desc`: `Forest Fire` 122,305; `<null>` 133
- `notation`: `Burnt area` 102,153; `Active Flames` 13,100; `Previous burnt area` 5,285; `Fire Fronts` 1,782; `<null>` 118
- `det_method`: `Semi-automatic extraction` 108,327; `Photo-interpretation` 14,111
- `dmg_src_name`: `Sentinel-2` 110,014; `Landsat-8` 8,732; `SPOT-6-7` 3,692

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr765/emsr765-observed-event/emsr765-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR765](../README.md).
- AOI outlines: `aoi_number` joins [emsr765-analysis-extent](../emsr765-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR765' selects these rows.
