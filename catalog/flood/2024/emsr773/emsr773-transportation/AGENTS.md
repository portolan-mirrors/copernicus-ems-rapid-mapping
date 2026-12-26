# emsr773-transportation: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 03 Horta Sud, 05 Letur, 07 Fuenterrobles, 08 Caudete de las Fuentes, 09 Chera, 10 Cheste, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna.

Layers `transportationL`, `transportationP`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI03_GRA_PRODUCT_v2.zip`, `EMSR773_AOI05_GRA_PRODUCT_v1.zip`, `EMSR773_AOI07_GRA_PRODUCT_v1.zip`, `EMSR773_AOI08_GRA_PRODUCT_v1.zip`, `EMSR773_AOI09_GRA_PRODUCT_v1.zip`, `EMSR773_AOI10_GRA_PRODUCT_v1.zip`, `EMSR773_AOI12_GRA_PRODUCT_v1.zip`, `EMSR773_AOI13_GRA_PRODUCT_v1.zip`, `EMSR773_AOI14_GRA_MONIT01_v1.zip`, `EMSR773_AOI14_GRA_PRODUCT_v1.zip`, `EMSR773_AOI15_GRA_PRODUCT_v1.zip`, `EMSR773_AOI16_GRA_PRODUCT_v1.zip`, `EMSR773_AOI17_GRA_PRODUCT_v2.zip`, `EMSR773_AOI18_GRA_PRODUCT_v1.zip`, `EMSR773_AOI19_GRA_PRODUCT_v1.zip`, `EMSR773_AOI20_GRA_PRODUCT_v1.zip`, `EMSR773_AOI21_GRA_PRODUCT_v1.zip`, `EMSR773_AOI22_GRA_PRODUCT_v1.zip`, `EMSR773_AOI26_GRA_PRODUCT_v1.zip`, `EMSR773_AOI27_GRA_PRODUCT_v1.zip`, `EMSR773_AOI28_GRA_PRODUCT_v1.zip`, `EMSR773_AOI29_GRA_PRODUCT_v1.zip`, `EMSR773_AOI30_GRA_PRODUCT_v1.zip`, `EMSR773_AOI31_GRA_PRODUCT_v1.zip`, `EMSR773_AOI33_GRA_PRODUCT_v1.zip`, `EMSR773_AOI34_GRA_PRODUCT_v1.zip`, `EMSR773_AOI35_GRA_PRODUCT_v1.zip`, `EMSR773_AOI36_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 7,807; `transportationP` 11; `transportationA` 1
- `product_type`: `GRA` 7,819
- `notation`: `Not Applicable` 7,819
- `det_method`: `Photo-interpretation` 7,819
- `damage_gra`: `Possibly damaged` 6,422; `Damaged` 973; `Destroyed` 424
- `obj_type`: `211-Highways, Streets and Roads` 7,593; `212-Railways` 199; `214-Bridges, Elevated Highways, Tunnels and Subways` 24; `213-Airfield` 3
- `info`: `21122-Local Road` 3,768; `21123-No Driveway` 1,693; `21124-Cart Track` 1,683; `2111-Highways` 227; `2121-Long-distance railways` 121; `21121-Secondary Road` 100; `21120-Primary Road` 90; `21221-Subway` 49; `997-Not Applicable` 32; `21210-Railway Yard` 29; `2141-Bridges and elevated highways` 23; `2130-Airfield runways` 2; `21123` 1; `21312-Helipad` 1
- `dmg_src_name`: `GeoEye-1` 4,700; `Plane Imagery` 2,106; `Pleiades-1A-1B` 934; `Drone Imagery` 49; `Worldview-2` 30
- `or_src_name`: `Open Street Map` 7,590; `ESRI World Imagery` 97; `WorldView-2` 93; `Worldview-2` 17; `WorldView-3` 16; `Pleiades-1A-1B` 5; `Plane Imagery` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-transportation/emsr773-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- AOI outlines: `aoi_number` joins [emsr773-analysis-extent](../emsr773-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
