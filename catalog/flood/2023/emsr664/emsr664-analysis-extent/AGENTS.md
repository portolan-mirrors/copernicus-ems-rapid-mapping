# emsr664-analysis-extent: agent guide

EMSR664, Flood in Italy (Italy), activated 2023-05-16. AOIs: 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR664_AOI01_DEL_MONIT01_v1.zip`, `EMSR664_AOI01_DEL_MONIT02_v2.zip`, `EMSR664_AOI01_DEL_MONIT03_v1.zip`, `EMSR664_AOI01_DEL_PRODUCT_v1.zip`, `EMSR664_AOI01_GRA_PRODUCT_v2.zip`, `EMSR664_AOI02_GRA_PRODUCT_v1.zip`, `EMSR664_AOI03_GRA_PRODUCT_v1.zip`, `EMSR664_AOI04_GRA_PRODUCT_v1.zip`, `EMSR664_AOI05_GRA_PRODUCT_v2.zip`, `EMSR664_AOI06_GRA_PRODUCT_v1.zip`, `EMSR664_AOI07_GRA_PRODUCT_v2.zip`, `EMSR664_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 187; `areaOfInterestA` 12
- `product_type`: `GRA` 171; `DEL` 28
- `obj_type`: `Not Analysed` 118; `Image Footprint` 39; `Not Analysed - No data` 30; `<null>` 12
- `or_src_name`: `SPOT-6-7` 126; `WorldView-2` 23; `COSMO-SkyMed` 14; `<null>` 12; `Pleiades-1A-1B` 9; `Sentinel-2` 5; `PAZ-1` 3; `ESRI World Imagery` 2; `Drone Imagery` 2; `RADARSAT-2` 2; `Pleiades Neo` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-analysis-extent/emsr664-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR664](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR664' selects this activation's. Not in it: `imageFootprintA`.
