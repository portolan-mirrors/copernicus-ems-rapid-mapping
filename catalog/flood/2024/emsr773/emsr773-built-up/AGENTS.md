# emsr773-built-up: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 03 Horta Sud, 05 Letur, 10 Cheste, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI03_GRA_PRODUCT_v2.zip`, `EMSR773_AOI05_GRA_PRODUCT_v1.zip`, `EMSR773_AOI10_GRA_PRODUCT_v1.zip`, `EMSR773_AOI12_GRA_PRODUCT_v1.zip`, `EMSR773_AOI13_GRA_PRODUCT_v1.zip`, `EMSR773_AOI14_GRA_MONIT01_v1.zip`, `EMSR773_AOI14_GRA_PRODUCT_v1.zip`, `EMSR773_AOI15_GRA_PRODUCT_v1.zip`, `EMSR773_AOI16_GRA_PRODUCT_v1.zip`, `EMSR773_AOI17_GRA_PRODUCT_v2.zip`, `EMSR773_AOI18_GRA_PRODUCT_v1.zip`, `EMSR773_AOI19_GRA_PRODUCT_v1.zip`, `EMSR773_AOI20_GRA_PRODUCT_v1.zip`, `EMSR773_AOI21_GRA_PRODUCT_v1.zip`, `EMSR773_AOI26_GRA_PRODUCT_v1.zip`, `EMSR773_AOI27_GRA_PRODUCT_v1.zip`, `EMSR773_AOI28_GRA_PRODUCT_v1.zip`, `EMSR773_AOI29_GRA_PRODUCT_v1.zip`, `EMSR773_AOI30_GRA_PRODUCT_v1.zip`, `EMSR773_AOI31_GRA_PRODUCT_v1.zip`, `EMSR773_AOI33_GRA_PRODUCT_v1.zip`, `EMSR773_AOI34_GRA_PRODUCT_v1.zip`, `EMSR773_AOI35_GRA_PRODUCT_v1.zip`, `EMSR773_AOI36_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 8,195
- `product_type`: `GRA` 8,195
- `notation`: `Building point` 8,195
- `det_method`: `Photo-interpretation` 8,185; `Not Applicable` 10
- `damage_gra`: `Damaged` 4,968; `Possibly damaged` 3,011; `Destroyed` 216
- `obj_type`: `12-Non-residential Buildings` 4,037; `11-Residential Buildings` 2,578; `995-Unclassified` 1,580
- `info`: `997-Not Applicable` 6,614; `1251-Industrial buildings` 870; `127-Other non-residential buildings` 290; `1271-Non-residential farm buildings` 143; `123-Wholesale and retail trade buildings` 128; `125-Industrial buildings and warehouses` 46; `122-Office buildings` 38; `1252-Reservoirs, silos and warehouses` 32; `1263-School, university and research buildings` 14; `1272-Buildings used as places of worship and for religious activities` 4; `1211-Hotel buildings` 4; `1264-Hospital or institutional care buildings` 2; `1274-Other buildings not elsewhere classified` 2; `1221-Institutional` 2; `1265-Sports halls` 2; `1223-Fire station` 1; `1241-Communication buildings, stations, terminals and associated buildings` 1; `1261-Public entertainment buildings` 1; `1273-Historic or protected monuments` 1
- `dmg_src_name`: `GeoEye-1` 4,036; `Plane Imagery` 2,673; `Pleiades-1A-1B` 1,373; `Drone Imagery` 113
- `or_src_name`: `Open Street Map` 4,400; `GeoEye-1` 2,220; `ESRI World Imagery` 769; `WorldView-2` 328; `WorldView-3` 299; `Pleiades-1A-1B` 148; `Plane Imagery` 30; `Pleiades Neo` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-built-up/emsr773-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- AOI outlines: `aoi_number` joins [emsr773-analysis-extent](../emsr773-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR773' selects these rows.
