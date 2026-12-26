# emsr756-transportation: agent guide

EMSR756, Flood in South West Poland (Poland, Czechia), activated 2024-09-13. AOIs: 13 Klodzko, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR756_AOI13_GRA_PRODUCT_v1.zip`, `EMSR756_AOI15_GRA_MONIT01_v1.zip`, `EMSR756_AOI15_GRA_PRODUCT_v1.zip`, `EMSR756_AOI16_GRA_PRODUCT_v1.zip`, `EMSR756_AOI17_GRA_PRODUCT_v1.zip`, `EMSR756_AOI18_GRA_PRODUCT_v1.zip`, `EMSR756_AOI19_GRA_MONIT01_v1.zip`, `EMSR756_AOI19_GRA_PRODUCT_v1.zip`, `EMSR756_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,009; `transportationP` 3
- `product_type`: `GRA` 1,012
- `notation`: `Not Applicable` 1,012
- `det_method`: `Photo-interpretation` 1,011; `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 606; `Damaged` 239; `Destroyed` 167
- `obj_type`: `211-Highways, Streets and Roads` 997; `212-Railways` 10; `214-Bridges, Elevated Highways, Tunnels and Subways` 5
- `info`: `21122-Local Road` 492; `21123-No Driveway` 265; `21124-Cart Track` 170; `21120-Primary Road` 47; `21121-Secondary Road` 23; `2121-Long-distance railways` 10; `997-Not Applicable` 3; `2141-Bridges and elevated highways` 2
- `dmg_src_name`: `GeoEye-1` 816; `WorldView-3` 196
- `or_src_name`: `Open Street Map` 1,006; `WorldView-3` 3; `PlanetScope` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-transportation/emsr756-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR756](../README.md).
- AOI outlines: `aoi_number` joins [emsr756-analysis-extent](../emsr756-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
