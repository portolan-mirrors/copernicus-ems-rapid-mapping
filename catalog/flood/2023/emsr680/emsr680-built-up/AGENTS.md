# emsr680-built-up: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 12 Krapje, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI05_GRA_PRODUCT_v1.zip`, `EMSR680_AOI06_GRA_PRODUCT_v1.zip`, `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI09_GRA_PRODUCT_v2.zip`, `EMSR680_AOI12_GRA_PRODUCT_v1.zip`, `EMSR680_AOI13_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 884
- `product_type`: `GRA` 884
- `notation`: `Building point` 884
- `det_method`: `Photo-interpretation` 873; `Not Applicable` 11
- `damage_gra`: `Possibly damaged` 646; `Damaged` 183; `Destroyed` 55
- `obj_type`: `11-Residential Buildings` 780; `12-Non-residential Buildings` 94; `995-Unclassified` 10
- `info`: `997-Not Applicable` 793; `127-Other non-residential buildings` 41; `1274-Other buildings not elsewhere classified` 18; `1271-Non-residential farm buildings` 15; `125-Industrial buildings and warehouses` 6; `1241-Communication buildings, stations, terminals and associated buildings` 5; `1251-Industrial buildings` 4; `123-Wholesale and retail trade buildings` 1; `1265-Sports halls` 1
- `dmg_src_name`: `Pleiades-1A-1B` 461; `Aerial Imagery` 407; `WorldView-2` 9; `GeoEye-1` 6; `Not Applicable` 1
- `or_src_name`: `SPOT-6-7` 329; `Open Street Map` 270; `GeoEye-1` 238; `ESRI World Imagery` 33; `Aerial Imagery` 13; `Not Applicable` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-built-up/emsr680-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- AOI outlines: `aoi_number` joins [emsr680-analysis-extent](../emsr680-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR680' selects these rows.
