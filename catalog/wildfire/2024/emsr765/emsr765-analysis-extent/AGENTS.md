# emsr765-analysis-extent: agent guide

EMSR765, Wildfire in Bolivia (Bolivia), activated 2024-09-23. AOIs: 01 El Macho, 02 El Presto, 03 El Peleador, 04 La Madre, 05 Perro Cansado, 06 Puente de San Pablo, 07 Baures, 08 El Carmen, 09 Loreto, 10 Ascensión de Guarayos, 11 Los Limos, 12 Masicuri, 13 San Matias, 14 San Rafael.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR765_AOI01_DEL_MONIT01_v1.zip`, `EMSR765_AOI01_DEL_MONIT02_v1.zip`, `EMSR765_AOI01_DEL_MONIT03_v1.zip`, `EMSR765_AOI01_DEL_PRODUCT_v2.zip`, `EMSR765_AOI02_DEL_MONIT01_v2.zip`, `EMSR765_AOI02_DEL_MONIT02_v1.zip`, `EMSR765_AOI02_DEL_MONIT03_v1.zip`, `EMSR765_AOI02_DEL_PRODUCT_v1.zip`, `EMSR765_AOI03_DEL_MONIT01_v1.zip`, `EMSR765_AOI03_DEL_MONIT02_v1.zip`, `EMSR765_AOI03_DEL_MONIT03_v1.zip`, `EMSR765_AOI03_DEL_MONIT04_v1.zip`, `EMSR765_AOI03_DEL_PRODUCT_v1.zip`, `EMSR765_AOI04_DEL_MONIT01_v1.zip`, `EMSR765_AOI04_DEL_MONIT02_v1.zip`, `EMSR765_AOI04_DEL_MONIT03_v1.zip`, `EMSR765_AOI04_DEL_PRODUCT_v1.zip`, `EMSR765_AOI05_DEL_MONIT01_v2.zip`, `EMSR765_AOI05_DEL_MONIT02_v1.zip`, `EMSR765_AOI05_DEL_MONIT03_v2.zip`, `EMSR765_AOI05_DEL_PRODUCT_v2.zip`, `EMSR765_AOI06_DEL_MONIT01_v1.zip`, `EMSR765_AOI06_DEL_PRODUCT_v2.zip`, `EMSR765_AOI07_DEL_MONIT01_v1.zip`, `EMSR765_AOI07_DEL_MONIT02_v1.zip`, `EMSR765_AOI07_DEL_PRODUCT_v2.zip`, `EMSR765_AOI08_DEL_MONIT01_v1.zip`, `EMSR765_AOI08_DEL_MONIT02_v1.zip`, `EMSR765_AOI08_DEL_PRODUCT_v2.zip`, `EMSR765_AOI09_DEL_MONIT01_v1.zip`, `EMSR765_AOI09_DEL_MONIT02_v2.zip`, `EMSR765_AOI09_DEL_PRODUCT_v2.zip`, `EMSR765_AOI10_DEL_MONIT01_v1.zip`, `EMSR765_AOI10_DEL_MONIT02_v1.zip`, `EMSR765_AOI10_DEL_PRODUCT_v2.zip`, `EMSR765_AOI11_DEL_MONIT01_v1.zip`, `EMSR765_AOI11_DEL_PRODUCT_v1.zip`, `EMSR765_AOI12_DEL_PRODUCT_v1.zip`, `EMSR765_AOI13_DEL_PRODUCT_v1.zip`, `EMSR765_AOI14_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17,397; `areaOfInterestA` 40
- `product_type`: `DEL` 17,437
- `obj_type`: `Not Analysed` 17,301; `Image Footprint` 83; `<null>` 40; `Not Analysed - No data` 13
- `or_src_name`: `Sentinel-2` 14,070; `Landsat-8` 3,307; `<null>` 40; `SPOT-6-7` 19; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr765/emsr765-analysis-extent/emsr765-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR765](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR765' selects this activation's. Not in it: `imageFootprintA`.
