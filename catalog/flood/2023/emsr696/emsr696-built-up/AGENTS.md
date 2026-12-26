# emsr696-built-up: agent guide

EMSR696, Flood in Libya (Libya), activated 2023-09-12. AOIs: 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR696_AOI01_GRA_PRODUCT_v1.zip`, `EMSR696_AOI02_GRA_PRODUCT_v2.zip`, `EMSR696_AOI03_GRA_PRODUCT_v2.zip`, `EMSR696_AOI04_GRA_PRODUCT_v1.zip`, `EMSR696_AOI05_GRA_PRODUCT_v1.zip`, `EMSR696_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 30,842
- `product_type`: `GRA` 30,842
- `notation`: `Building point` 30,842
- `det_method`: `Photo-interpretation` 30,842
- `damage_gra`: `Possibly damaged` 20,082; `Damaged` 9,722; `Destroyed` 1,038
- `obj_type`: `11-Residential Buildings` 25,929; `995-Unclassified` 3,191; `12-Non-residential Buildings` 1,722
- `info`: `997-Not Applicable` 29,463; `127-Other non-residential buildings` 1,262; `1251-Industrial buildings` 55; `127` 24; `1263-School, university and research buildings` 9; `1252-Reservoirs, silos and warehouses` 7; `1272-Buildings used as places of worship and for religious activities` 7; `1280-Cemetery` 7; `123-Wholesale and retail trade buildings` 2; `1211-Hotel buildings` 2; `1241-Communication buildings, stations, terminals and associated buildings` 1; `1221-Institutional` 1; `1274-Other buildings not elsewhere classified` 1; `1264-Hospital or institutional care buildings` 1
- `dmg_src_name`: `Pleiades-1A-1B` 17,675; `GeoEye-1` 9,178; `WorldView-2` 3,602; `Other` 387
- `or_src_name`: `ESRI World Imagery` 19,809; `WorldView-2` 3,602; `Pleiades-1A-1B` 3,569; `Open Street Map` 3,499; `Other` 363

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-built-up/emsr696-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR696](../README.md).
- AOI outlines: `aoi_number` joins [emsr696-analysis-extent](../emsr696-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR696' selects these rows.
