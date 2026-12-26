# emsr831-analysis-extent: agent guide

EMSR831, Wildfire in Beiras e Serra da Estrela, Portugal (Portugal), activated 2025-08-11. AOIs: 01 Trancoso, 02 Barroca Grande.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR831_AOI01_DEL_MONIT01_v1.zip`, `EMSR831_AOI01_DEL_MONIT02_v1.zip`, `EMSR831_AOI01_DEL_MONIT03_v1.zip`, `EMSR831_AOI01_DEL_MONIT04_v1.zip`, `EMSR831_AOI01_DEL_MONIT05_v1.zip`, `EMSR831_AOI01_DEL_MONIT06_v1.zip`, `EMSR831_AOI01_DEL_PRODUCT_v1.zip`, `EMSR831_AOI01_FEP_PRODUCT_v1.zip`, `EMSR831_AOI02_DEL_MONIT01_v1.zip`, `EMSR831_AOI02_DEL_MONIT02_v1.zip`, `EMSR831_AOI02_DEL_MONIT03_v1.zip`, `EMSR831_AOI02_DEL_MONIT04_v2.zip`, `EMSR831_AOI02_DEL_MONIT05_v1.zip`, `EMSR831_AOI02_DEL_MONIT06_v1.zip`, `EMSR831_AOI02_DEL_MONIT07_v1.zip`, `EMSR831_AOI02_DEL_MONIT08_v2.zip`, `EMSR831_AOI02_DEL_MONIT09_v1.zip`, `EMSR831_AOI02_DEL_MONIT10_v1.zip`, `EMSR831_AOI02_DEL_PRODUCT_v1.zip`, `EMSR831_AOI02_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 2,970; `imageFootprintA` 39; `areaOfInterestA` 20
- `product_type`: `DEL` 2,069; `FEP` 960
- `obj_type`: `Not Analysed` 2,970; `Image Footprint` 38; `<null>` 20; `Not Analysed - No data` 1
- `or_src_name`: `SPOT-6-7` 1,294; `Sentinel-2` 1,052; `GeoEye-1` 622; `PlanetScope` 21; `<null>` 20; `WorldView-2` 11; `Legion` 8; `Landsat-8` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr831/emsr831-analysis-extent/emsr831-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR831](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR831' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
