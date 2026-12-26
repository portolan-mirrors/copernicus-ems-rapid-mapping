# emsr867-built-up: agent guide

EMSR867, Tropical Cyclone GEZANI-26 in Madagascar (Madagascar), activated 2026-02-11. AOIs: 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR867_AOI01_GRA_MONIT01_v1.zip`, `EMSR867_AOI01_GRA_PRODUCT_v3.zip`, `EMSR867_AOI02_GRA_PRODUCT_v2.zip`, `EMSR867_AOI03_GRA_MONIT01_v1.zip`, `EMSR867_AOI03_GRA_PRODUCT_v2.zip`, `EMSR867_AOI04_GRA_PRODUCT_v2.zip`, `EMSR867_AOI07_GRA_PRODUCT_v1.zip`, `EMSR867_AOI08_GRA_MONIT01_v1.zip`, `EMSR867_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 44,019
- `product_type`: `GRA` 44,019
- `notation`: `Building point` 44,019
- `det_method`: `Photo-interpretation` 44,014; `Not Applicable` 5
- `damage_gra`: `Possibly damaged` 17,717; `Damaged` 14,326; `Destroyed` 11,976
- `obj_type`: `11-Residential Buildings` 40,656; `12-Non-residential Buildings` 3,363
- `info`: `997-Not Applicable` 40,656; `127-Other non-residential buildings` 2,450; `125-Industrial buildings and warehouses` 661; `1263-School, university and research buildings` 62; `123-Wholesale and retail trade buildings` 47; `1274-Other buildings not elsewhere classified` 42; `1280-Cemetery` 33; `1264-Hospital or institutional care buildings` 24; `121-Hotels and similar buildings` 16; `1271-Non-residential farm buildings` 11; `1212-Other short-stay accommodation buildings` 9; `1211-Hotel buildings` 6; `1265-Sports halls` 2
- `dmg_src_name`: `Legion` 37,272; `Pleiades-1A-1B` 6,664; `WorldView-3` 83
- `or_src_name`: `Pleiades Neo` 35,702; `ESRI World Imagery` 8,219; `Open Street Map` 98

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-built-up/emsr867-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR867](../README.md).
- AOI outlines: `aoi_number` joins [emsr867-analysis-extent](../emsr867-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR867' selects these rows.
