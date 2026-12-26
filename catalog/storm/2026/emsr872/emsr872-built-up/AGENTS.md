# emsr872-built-up: agent guide

EMSR872, Tropical Cyclone Sinlaku in Micronesia (Micronesia), activated 2026-04-21. AOIs: 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan, 15 Ruo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR872_AOI01_GRA_PRODUCT_v2.zip`, `EMSR872_AOI02_GRA_MONIT01_v1.zip`, `EMSR872_AOI02_GRA_PRODUCT_v1.zip`, `EMSR872_AOI03_GRA_PRODUCT_v2.zip`, `EMSR872_AOI04_GRA_PRODUCT_v1.zip`, `EMSR872_AOI05_GRA_PRODUCT_v1.zip`, `EMSR872_AOI06_GRA_PRODUCT_v2.zip`, `EMSR872_AOI07_GRA_PRODUCT_v2.zip`, `EMSR872_AOI08_GRA_PRODUCT_v3.zip`, `EMSR872_AOI09_GRA_PRODUCT_v3.zip`, `EMSR872_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,417
- `product_type`: `GRA` 1,417
- `notation`: `Building point` 1,417
- `det_method`: `Photo-interpretation` 1,407; `Not Applicable` 10
- `damage_gra`: `Possibly damaged` 902; `Damaged` 347; `Destroyed` 168
- `obj_type`: `11-Residential Buildings` 893; `995-Unclassified` 454; `12-Non-residential Buildings` 70
- `info`: `997-Not Applicable` 1,347; `127-Other non-residential buildings` 61; `1274-Other buildings not elsewhere classified` 8; `123-Wholesale and retail trade buildings` 1
- `dmg_src_name`: `WorldView-3` 649; `WorldView-2` 568; `Legion` 200
- `or_src_name`: `Open Street Map` 1,282; `WorldView-2` 62; `Legion` 59; `WorldView-3` 13; `Overture` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-built-up/emsr872-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR872](../README.md).
- AOI outlines: `aoi_number` joins [emsr872-analysis-extent](../emsr872-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR872' selects these rows.
