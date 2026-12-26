# emsr773-observed-event: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 01 Valencia province, 02 Plana de Utiel, 03 Horta Sud, 04 Algemesi, 05 Letur, 06 Castellon province, 07 Fuenterrobles, 08 Caudete de las Fuentes, 09 Chera, 10 Cheste, 11 Yatova, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI01_DEL_MONIT01_v1.zip`, `EMSR773_AOI01_DEL_MONIT02_v1.zip`, `EMSR773_AOI01_DEL_MONIT03_v1.zip`, `EMSR773_AOI01_DEL_MONIT04_v1.zip`, `EMSR773_AOI01_DEL_PRODUCT_v1.zip`, `EMSR773_AOI02_DEL_PRODUCT_v2.zip`, `EMSR773_AOI03_DEL_PRODUCT_v1.zip`, `EMSR773_AOI03_GRA_PRODUCT_v2.zip`, `EMSR773_AOI04_DEL_PRODUCT_v1.zip`, `EMSR773_AOI05_GRA_PRODUCT_v1.zip`, `EMSR773_AOI06_DEL_MONIT01_v1.zip`, `EMSR773_AOI07_GRA_PRODUCT_v1.zip`, `EMSR773_AOI08_GRA_PRODUCT_v1.zip`, `EMSR773_AOI09_GRA_PRODUCT_v1.zip`, `EMSR773_AOI10_GRA_PRODUCT_v1.zip`, `EMSR773_AOI11_DEL_PRODUCT_v1.zip`, `EMSR773_AOI12_GRA_PRODUCT_v1.zip`, `EMSR773_AOI13_GRA_PRODUCT_v1.zip`, `EMSR773_AOI14_GRA_MONIT01_v1.zip`, `EMSR773_AOI14_GRA_PRODUCT_v1.zip`, `EMSR773_AOI15_GRA_PRODUCT_v1.zip`, `EMSR773_AOI16_GRA_PRODUCT_v1.zip`, `EMSR773_AOI17_GRA_PRODUCT_v2.zip`, `EMSR773_AOI18_GRA_PRODUCT_v1.zip`, `EMSR773_AOI19_GRA_PRODUCT_v1.zip`, `EMSR773_AOI20_GRA_PRODUCT_v1.zip`, `EMSR773_AOI21_GRA_PRODUCT_v1.zip`, `EMSR773_AOI22_GRA_PRODUCT_v1.zip`, `EMSR773_AOI26_GRA_PRODUCT_v1.zip`, `EMSR773_AOI27_GRA_PRODUCT_v1.zip`, `EMSR773_AOI28_GRA_PRODUCT_v1.zip`, `EMSR773_AOI29_GRA_PRODUCT_v1.zip`, `EMSR773_AOI30_GRA_PRODUCT_v1.zip`, `EMSR773_AOI31_GRA_PRODUCT_v1.zip`, `EMSR773_AOI33_GRA_PRODUCT_v1.zip`, `EMSR773_AOI34_GRA_PRODUCT_v1.zip`, `EMSR773_AOI35_GRA_PRODUCT_v1.zip`, `EMSR773_AOI36_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 14,350; `observedEventA` 8,173; `maximumFloodExtentA` 3,692; `observedEventP` 3
- `product_type`: `DEL` 22,816; `GRA` 3,402
- `event_type`: `<null>` 14,350; `5-Flood` 11,784; `6-Mass Movement` 84
- `obj_desc`: `Estimated Flood Depth` 14,350; `Flash flood` 8,191; `Riverine flood` 3,593; `Mudflow` 60; `Debris, Rockfall` 18; `Landslide` 6
- `notation`: `<null>` 14,350; `Flooded area` 4,922; `Maximum flood extent` 3,692; `Flood trace` 3,156; `Not Applicable` 84; `Erosion` 11; `Dike breach` 3
- `det_method`: `Semi-automatic extraction` 22,948; `Photo-interpretation` 3,270
- `dmg_src_name`: `Not Applicable` 18,042; `GeoEye-1` 3,027; `Sentinel-2` 1,526; `Plane Imagery` 1,174; `ICEYE` 795; `Landsat-8` 371; `Pleiades-1A-1B` 290; `COSMO-SkyMed` 281; `Drone Imagery` 218; `Sentinel-1` 182; `WorldView-2` 176; `SPOT-6-7` 114; `Worldview-2` 22
- `value`: `<null>` 11,868; `Below 0.50` 6,155; `0.50 - 1.00` 3,961; `1.00 - 2.00` 2,559; `2.00 - 4.00` 1,134; `4.00 - 6.00` 541

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-observed-event/emsr773-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- AOI outlines: `aoi_number` joins [emsr773-analysis-extent](../emsr773-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR773' selects these rows.
