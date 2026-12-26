# emsr702-built-up: agent guide

EMSR702, Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Vanuatu), activated 2023-10-24. AOIs: 02 Walarano, 03 Tikopia, 04 Utupua, 05 Nendo, 08 Maewo, 10 Leviamp, 12 Lakatori, 13 Pentecoste, 14 Ambrym.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR702_AOI02_GRA_PRODUCT_v1.zip`, `EMSR702_AOI03_GRA_MONIT01_v3.zip`, `EMSR702_AOI04_GRA_PRODUCT_v1.zip`, `EMSR702_AOI05_GRA_MONIT01_v2.zip`, `EMSR702_AOI05_GRA_PRODUCT_v2.zip`, `EMSR702_AOI08_GRA_PRODUCT_v1.zip`, `EMSR702_AOI10_GRA_PRODUCT_v2.zip`, `EMSR702_AOI12_GRA_PRODUCT_v1.zip`, `EMSR702_AOI13_GRA_MONIT01_v1.zip`, `EMSR702_AOI13_GRA_PRODUCT_v2.zip`, `EMSR702_AOI14_GRA_MONIT01_v1.zip`, `EMSR702_AOI14_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 9,484
- `product_type`: `GRA` 9,484
- `notation`: `Building point` 9,484
- `det_method`: `Photo-interpretation` 9,400; `Not Applicable` 84
- `damage_gra`: `Possibly damaged` 4,572; `Destroyed` 3,015; `Damaged` 1,897
- `obj_type`: `11-Residential Buildings` 8,918; `995-Unclassified` 327; `12-Non-residential Buildings` 239
- `info`: `997-Not Applicable` 9,245; `127-Other non-residential buildings` 232; `1272-Buildings used as places of worship and for religious activities` 3; `123-Wholesale and retail trade buildings` 2; `1241-Communication buildings, stations, terminals and associated buildings` 2
- `dmg_src_name`: `Pleiades-1A-1B` 7,033; `WorldView-2` 2,106; `Pleiades Neo` 237; `Pleiades-Neo` 62; `GeoEye-1` 46
- `or_src_name`: `Pleiades-1A-1B` 6,518; `Open Street Map` 2,733; `WorldView-2` 109; `Pleiades Neo` 54; `GeoEye-1` 36; `Pleiades-Neo` 34

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-built-up/emsr702-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR702](../README.md).
- AOI outlines: `aoi_number` joins [emsr702-analysis-extent](../emsr702-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR702' selects these rows.
