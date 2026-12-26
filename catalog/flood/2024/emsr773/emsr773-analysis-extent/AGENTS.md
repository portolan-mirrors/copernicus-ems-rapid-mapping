# emsr773-analysis-extent: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 01 Valencia province, 02 Plana de Utiel, 03 Horta Sud, 04 Algemesi, 05 Letur, 06 Castellon province, 07 Fuenterrobles, 08 Caudete de las Fuentes, 09 Chera, 10 Cheste, 11 Yatova, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI01_DEL_MONIT01_v1.zip`, `EMSR773_AOI01_DEL_MONIT02_v1.zip`, `EMSR773_AOI01_DEL_MONIT03_v1.zip`, `EMSR773_AOI01_DEL_MONIT04_v1.zip`, `EMSR773_AOI01_DEL_PRODUCT_v1.zip`, `EMSR773_AOI02_DEL_PRODUCT_v2.zip`, `EMSR773_AOI03_DEL_PRODUCT_v1.zip`, `EMSR773_AOI03_GRA_PRODUCT_v2.zip`, `EMSR773_AOI04_DEL_PRODUCT_v1.zip`, `EMSR773_AOI05_GRA_PRODUCT_v1.zip`, `EMSR773_AOI06_DEL_MONIT01_v1.zip`, `EMSR773_AOI07_GRA_PRODUCT_v1.zip`, `EMSR773_AOI08_GRA_PRODUCT_v1.zip`, `EMSR773_AOI09_GRA_PRODUCT_v1.zip`, `EMSR773_AOI10_GRA_PRODUCT_v1.zip`, `EMSR773_AOI11_DEL_PRODUCT_v1.zip`, `EMSR773_AOI12_GRA_PRODUCT_v1.zip`, `EMSR773_AOI13_GRA_PRODUCT_v1.zip`, `EMSR773_AOI14_GRA_MONIT01_v1.zip`, `EMSR773_AOI14_GRA_PRODUCT_v1.zip`, `EMSR773_AOI15_GRA_PRODUCT_v1.zip`, `EMSR773_AOI16_GRA_PRODUCT_v1.zip`, `EMSR773_AOI17_GRA_PRODUCT_v2.zip`, `EMSR773_AOI18_GRA_PRODUCT_v1.zip`, `EMSR773_AOI19_GRA_PRODUCT_v1.zip`, `EMSR773_AOI20_GRA_PRODUCT_v1.zip`, `EMSR773_AOI21_GRA_PRODUCT_v1.zip`, `EMSR773_AOI22_GRA_PRODUCT_v1.zip`, `EMSR773_AOI26_GRA_PRODUCT_v1.zip`, `EMSR773_AOI27_GRA_PRODUCT_v1.zip`, `EMSR773_AOI28_GRA_PRODUCT_v1.zip`, `EMSR773_AOI29_GRA_PRODUCT_v1.zip`, `EMSR773_AOI30_GRA_PRODUCT_v1.zip`, `EMSR773_AOI31_GRA_PRODUCT_v1.zip`, `EMSR773_AOI33_GRA_PRODUCT_v1.zip`, `EMSR773_AOI34_GRA_PRODUCT_v1.zip`, `EMSR773_AOI35_GRA_PRODUCT_v1.zip`, `EMSR773_AOI36_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 823; `areaOfInterestA` 38
- `product_type`: `DEL` 728; `GRA` 133
- `obj_type`: `Not Analysed` 731; `Image Footprint` 85; `<null>` 38; `Not Analysed - No data` 7
- `or_src_name`: `Sentinel-2` 539; `GeoEye-1` 184; `<null>` 38; `Worldview-2` 24; `Plane Imagery` 19; `Pleiades-1A-1B` 17; `ESRI World Imagery` 11; `WorldView-2` 10; `WorldView-3` 6; `SPOT-6-7` 5; `Sentinel-1` 2; `ICEYE` 2; `Pleiades Neo` 1; `COSMO-SkyMed` 1; `Drone Imagery` 1; `Landsat-8` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-analysis-extent/emsr773-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR773' selects this activation's. Not in it: `imageFootprintA`.
