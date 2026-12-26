# emsr661-transportation: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon.

Layers `transportationL`, `transportationP`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI01_GRA_PRODUCT_v1.zip`, `EMSR661_AOI02_GRA_PRODUCT_v1.zip`, `EMSR661_AOI03_GRA_PRODUCT_v1.zip`, `EMSR661_AOI04_GRA_PRODUCT_v1.zip`, `EMSR661_AOI05_GRA_PRODUCT_v1.zip`, `EMSR661_AOI06_GRA_PRODUCT_v1.zip`, `EMSR661_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,285; `transportationP` 18; `transportationA` 1
- `product_type`: `GRA` 1,304
- `notation`: `Not Applicable` 1,304
- `det_method`: `Photo-interpretation` 1,304
- `damage_gra`: `Damaged` 675; `Possibly damaged` 591; `Destroyed` 38
- `obj_type`: `211-Highways, Streets and Roads` 1,266; `214-Bridges, Elevated Highways, Tunnels and Subways` 19; `215-Harbours, waterways, dams and other waterworks` 10; `212-Railways` 9
- `info`: `21122-Local Road` 1,047; `21124-Cart Track` 197; `2141-Bridges and elevated highways` 19; `997-Not Applicable` 18; `2121-Long-distance railways` 9; `21511-Berthing Structure` 9; `21120-Primary Road` 4; `21510-Harbours` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1,275; `Pleiades Neo` 29
- `or_src_name`: `Open Street Map` 896; `WorldView-3` 266; `Pleiades-1A-1B` 141; `Not Applicable` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-transportation/emsr661-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- AOI outlines: `aoi_number` joins [emsr661-analysis-extent](../emsr661-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
