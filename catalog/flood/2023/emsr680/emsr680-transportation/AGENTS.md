# emsr680-transportation: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 10 Vucja, 11 Verzej, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI05_GRA_PRODUCT_v1.zip`, `EMSR680_AOI06_GRA_PRODUCT_v1.zip`, `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI09_GRA_PRODUCT_v2.zip`, `EMSR680_AOI10_GRA_PRODUCT_v1.zip`, `EMSR680_AOI11_GRA_PRODUCT_v1.zip`, `EMSR680_AOI13_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 426; `transportationP` 21
- `product_type`: `GRA` 447
- `notation`: `Not Applicable` 447
- `det_method`: `Photo-interpretation` 447
- `damage_gra`: `Possibly damaged` 260; `Damaged` 101; `Destroyed` 86
- `obj_type`: `211-Highways, Streets and Roads` 394; `214-Bridges, Elevated Highways, Tunnels and Subways` 53
- `info`: `21124-Cart Track` 216; `21122-Local Road` 145; `2141-Bridges and elevated highways` 53; `21121-Secondary Road` 32; `21120-Primary Road` 1
- `dmg_src_name`: `Aerial Imagery` 258; `Pleiades-1A-1B` 169; `WorldView-2` 11; `GeoEye-1` 9
- `or_src_name`: `Open Street Map` 394; `GeoEye-1` 30; `SPOT-6-7` 13; `Aerial Imagery` 5; `Pleiades-1A-1B` 3; `ESRI World Imagery` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-transportation/emsr680-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- AOI outlines: `aoi_number` joins [emsr680-analysis-extent](../emsr680-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
