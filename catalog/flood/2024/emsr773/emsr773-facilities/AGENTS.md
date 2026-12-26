# emsr773-facilities: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 03 Horta Sud, 05 Letur, 09 Chera, 10 Cheste, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 17 Alzira, 18 Alginet, 19 Llombai, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 33 Sot de Chera, 36 Paterna.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI03_GRA_PRODUCT_v2.zip`, `EMSR773_AOI05_GRA_PRODUCT_v1.zip`, `EMSR773_AOI09_GRA_PRODUCT_v1.zip`, `EMSR773_AOI10_GRA_PRODUCT_v1.zip`, `EMSR773_AOI13_GRA_PRODUCT_v1.zip`, `EMSR773_AOI14_GRA_MONIT01_v1.zip`, `EMSR773_AOI14_GRA_PRODUCT_v1.zip`, `EMSR773_AOI15_GRA_PRODUCT_v1.zip`, `EMSR773_AOI17_GRA_PRODUCT_v2.zip`, `EMSR773_AOI18_GRA_PRODUCT_v1.zip`, `EMSR773_AOI19_GRA_PRODUCT_v1.zip`, `EMSR773_AOI22_GRA_PRODUCT_v1.zip`, `EMSR773_AOI26_GRA_PRODUCT_v1.zip`, `EMSR773_AOI27_GRA_PRODUCT_v1.zip`, `EMSR773_AOI28_GRA_PRODUCT_v1.zip`, `EMSR773_AOI29_GRA_PRODUCT_v1.zip`, `EMSR773_AOI33_GRA_PRODUCT_v1.zip`, `EMSR773_AOI36_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 312; `facilitiesL` 103
- `product_type`: `GRA` 415
- `notation`: `Not Applicable` 415
- `det_method`: `Photo-interpretation` 415
- `damage_gra`: `Possibly damaged` 282; `Damaged` 123; `Destroyed` 10
- `obj_type`: `24-Other Civil Engineering Works` 297; `22-Pipelines, Communication and Electricity Lines` 101; `215-Harbours, waterways, dams and other waterworks` 12; `23-Complex Constructions on Industrial Sites` 5
- `info`: `2412-Other sport and recreation constructions` 219; `2411-Sports grounds` 66; `2224-Local electricity and telecommunication cables` 55; `2214-Long-distance electricity lines` 43; `241-Sport and recreation constructions` 10; `21512-Settling Basin` 9; `2301-Constructions for mining or extraction` 4; `221-Long-distance pipelines, communication and electricity lines` 3; `242-Other civil engineering works not elsewhere classified` 2; `2152-Dams` 2; `2302-Power plant constructions` 1; `21510` 1
- `dmg_src_name`: `GeoEye-1` 224; `Plane Imagery` 134; `Pleiades-1A-1B` 55; `Drone Imagery` 2
- `or_src_name`: `Open Street Map` 366; `ESRI World Imagery` 43; `CLC` 3; `WorldView-2` 1; `WorldView-3` 1; `Pleiades-1A-1B` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-facilities/emsr773-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- AOI outlines: `aoi_number` joins [emsr773-analysis-extent](../emsr773-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
