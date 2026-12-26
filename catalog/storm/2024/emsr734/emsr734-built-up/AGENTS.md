# emsr734-built-up: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 02 Carriacou, 03 Petite Martinique, 04 Union Island, 06 Mayreau, 07 Canouan, 08 Mustique, 09 Bequia, 12 Salt Savannah.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI02_GRA_PRODUCT_v2.zip`, `EMSR734_AOI03_GRA_PRODUCT_v1.zip`, `EMSR734_AOI04_GRA_PRODUCT_v3.zip`, `EMSR734_AOI06_GRA_PRODUCT_v3.zip`, `EMSR734_AOI07_GRA_PRODUCT_v1.zip`, `EMSR734_AOI08_GRA_PRODUCT_v1.zip`, `EMSR734_AOI09_GRA_PRODUCT_v2.zip`, `EMSR734_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 6,957
- `product_type`: `GRA` 6,957
- `notation`: `Building point` 6,957
- `det_method`: `Photo-interpretation` 6,692; `Not Applicable` 265
- `damage_gra`: `Destroyed` 2,358; `Damaged` 2,358; `Possibly damaged` 2,241
- `obj_type`: `11-Residential Buildings` 5,228; `995-Unclassified` 1,405; `12-Non-residential Buildings` 324
- `info`: `997-Not Applicable` 6,870; `1271-Non-residential farm buildings` 27; `121-Hotels and similar buildings` 23; `127-Other non-residential buildings` 10; `1211-Hotel buildings` 10; `123-Wholesale and retail trade buildings` 8; `1263-School, university and research buildings` 3; `1212-Other short-stay accommodation buildings` 2; `1242-Garage buildings` 1; `1241-Communication buildings, stations, terminals and associated buildings` 1; `1264-Hospital or institutional care buildings` 1; `1274-Other buildings not elsewhere classified` 1
- `dmg_src_name`: `Pleiades-1A-1B` 4,786; `WorldView-2` 2,112; `GeoEye-1` 59
- `or_src_name`: `Open Street Map` 4,618; `ESRI World Imagery` 1,240; `Pleiades-1A-1B` 807; `GeoEye-1` 278; `WorldView-2` 14

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-built-up/emsr734-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- AOI outlines: `aoi_number` joins [emsr734-analysis-extent](../emsr734-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR734' selects these rows.
