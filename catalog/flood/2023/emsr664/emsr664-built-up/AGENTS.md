# emsr664-built-up: agent guide

EMSR664, Flood in Italy (Italy), activated 2023-05-16. AOIs: 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR664_AOI01_GRA_PRODUCT_v2.zip`, `EMSR664_AOI02_GRA_PRODUCT_v1.zip`, `EMSR664_AOI03_GRA_PRODUCT_v1.zip`, `EMSR664_AOI04_GRA_PRODUCT_v1.zip`, `EMSR664_AOI05_GRA_PRODUCT_v2.zip`, `EMSR664_AOI06_GRA_PRODUCT_v1.zip`, `EMSR664_AOI07_GRA_PRODUCT_v2.zip`, `EMSR664_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 12,759
- `product_type`: `GRA` 12,759
- `notation`: `Building point` 12,759
- `det_method`: `Photo-interpretation` 12,752; `Not Applicable` 7
- `damage_gra`: `Possibly damaged` 9,414; `Damaged` 3,343; `Destroyed` 2
- `obj_type`: `995-Unclassified` 11,307; `12-Non-residential Buildings` 1,279; `11-Residential Buildings` 173
- `info`: `997-Not Applicable` 11,483; `1251-Industrial buildings` 718; `1252-Reservoirs, silos and warehouses` 328; `1271-Non-residential farm buildings` 110; `127-Other non-residential buildings` 47; `1272-Buildings used as places of worship and for religious activities` 37; `123-Wholesale and retail trade buildings` 10; `1263-School, university and research buildings` 9; `1274-Other buildings not elsewhere classified` 5; `1264-Hospital or institutional care buildings` 3; `1241-Communication buildings, stations, terminals and associated buildings` 3; `1211-Hotel buildings` 1; `1220-Administrative` 1; `122-Office buildings` 1; `125-Industrial buildings and warehouses` 1; `1262-Museums and libraries` 1; `1280-Cemetery` 1
- `dmg_src_name`: `SPOT-6-7` 7,218; `Pleiades-1A-1B` 5,178; `WorldView-2` 315; `Drone Imagery` 42; `Pleiades Neo` 6
- `or_src_name`: `Open Street Map` 12,659; `WorldView-2` 35; `SPOT-6-7` 31; `Pleiades-1A-1B` 19; `ESRI World Imagery` 15

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-built-up/emsr664-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR664](../README.md).
- AOI outlines: `aoi_number` joins [emsr664-analysis-extent](../emsr664-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR664' selects these rows.
