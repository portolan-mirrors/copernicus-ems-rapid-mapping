# emsr664-transportation: agent guide

EMSR664, Flood in Italy (Italy), activated 2023-05-16. AOIs: 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR664_AOI01_GRA_PRODUCT_v2.zip`, `EMSR664_AOI02_GRA_PRODUCT_v1.zip`, `EMSR664_AOI03_GRA_PRODUCT_v1.zip`, `EMSR664_AOI04_GRA_PRODUCT_v1.zip`, `EMSR664_AOI05_GRA_PRODUCT_v2.zip`, `EMSR664_AOI06_GRA_PRODUCT_v1.zip`, `EMSR664_AOI07_GRA_PRODUCT_v2.zip`, `EMSR664_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 9,585
- `product_type`: `GRA` 9,585
- `notation`: `Not Applicable` 9,585
- `det_method`: `Photo-interpretation` 9,579; `Not Applicable` 6
- `damage_gra`: `Possibly damaged` 8,040; `Damaged` 1,540; `Destroyed` 5
- `obj_type`: `211-Highways, Streets and Roads` 9,303; `212-Railways` 281; `214-Bridges, Elevated Highways, Tunnels and Subways` 1
- `info`: `21122-Local Road` 5,828; `21124-Cart Track` 1,585; `21121-Secondary Road` 920; `21120-Primary Road` 834; `2121-Long-distance railways` 281; `2111-Highways` 133; `21123-No Driveway` 3; `2141-Bridges and elevated highways` 1
- `dmg_src_name`: `Pleiades-1A-1B` 9,260; `SPOT-6-7` 193; `WorldView-2` 124; `Drone Imagery` 6; `Pleiades Neo` 2
- `or_src_name`: `Open Street Map` 9,578; `Pleiades-1A-1B` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-transportation/emsr664-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR664](../README.md).
- AOI outlines: `aoi_number` joins [emsr664-analysis-extent](../emsr664-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
