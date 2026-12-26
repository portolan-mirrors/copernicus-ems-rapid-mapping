# emsr900-analysis-extent: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 01 Brieva, 02 Villa del Prado, 03 La Atalaya, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI01_DEL_PRODUCT_v1.zip`, `EMSR900_AOI01_FEP_PRODUCT_v1.zip`, `EMSR900_AOI01_GRA_PRODUCT_v1.zip`, `EMSR900_AOI02_DEL_MONIT01_v1.zip`, `EMSR900_AOI02_DEL_MONIT02_v1.zip`, `EMSR900_AOI02_DEL_PRODUCT_v1.zip`, `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI03_DEL_MONIT01_v2.zip`, `EMSR900_AOI03_DEL_MONIT02_v1.zip`, `EMSR900_AOI03_DEL_MONIT03_v1.zip`, `EMSR900_AOI03_DEL_MONIT04_v1.zip`, `EMSR900_AOI03_DEL_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_MONIT01_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI05_GRA_PRODUCT_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 1,176; `imageFootprintA` 42; `areaOfInterestA` 18
- `product_type`: `DEL` 1,208; `GRA` 26; `FEP` 2
- `obj_type`: `Not Analysed` 1,176; `Image Footprint` 36; `<null>` 18; `Not Analysed - No data` 6
- `or_src_name`: `SPOT-6-7` 971; `Sentinel-2` 210; `<null>` 18; `WorldView-3` 15; `Legion` 9; `Pleiades-1A-1B` 6; `WorldView-2` 4; `ESRI World Imagery` 3

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-analysis-extent/emsr900-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR900' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
