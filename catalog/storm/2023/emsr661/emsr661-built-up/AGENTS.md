# emsr661-built-up: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI01_GRA_PRODUCT_v1.zip`, `EMSR661_AOI02_GRA_PRODUCT_v1.zip`, `EMSR661_AOI03_GRA_PRODUCT_v1.zip`, `EMSR661_AOI04_GRA_PRODUCT_v1.zip`, `EMSR661_AOI05_GRA_PRODUCT_v1.zip`, `EMSR661_AOI06_GRA_PRODUCT_v1.zip`, `EMSR661_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 28,208
- `product_type`: `GRA` 28,208
- `notation`: `Building point` 28,208
- `det_method`: `Photo-interpretation` 27,999; `Not Applicable` 209
- `damage_gra`: `Damaged` 13,695; `Destroyed` 10,830; `Possibly damaged` 3,683
- `obj_type`: `995-Unclassified` 22,629; `11-Residential Buildings` 4,940; `12-Non-residential Buildings` 639
- `info`: `997-Not Applicable` 27,872; `1263-School, university and research buildings` 212; `127-Other non-residential buildings` 68; `125-Industrial buildings and warehouses` 33; `1241-Communication buildings, stations, terminals and associated buildings` 9; `1251-Industrial buildings` 5; `1272-Buildings used as places of worship and for religious activities` 3; `1220-Administrative` 3; `1223-Fire station` 1; `1222-Police station` 1; `1211-Hotel buildings` 1
- `dmg_src_name`: `Pleiades-1A-1B` 26,142; `Pleiades Neo` 2,066
- `or_src_name`: `WorldView-3` 19,849; `Pleiades-1A-1B` 3,983; `Open Street Map` 2,310; `Pleiades Neo` 2,066

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-built-up/emsr661-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- AOI outlines: `aoi_number` joins [emsr661-analysis-extent](../emsr661-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR661' selects these rows.
