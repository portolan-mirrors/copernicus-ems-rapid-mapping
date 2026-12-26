# emsr696-transportation: agent guide

EMSR696, Flood in Libya (Libya), activated 2023-09-12. AOIs: 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah.

Layers `transportationL`, `transportationP`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR696_AOI01_GRA_PRODUCT_v1.zip`, `EMSR696_AOI02_GRA_PRODUCT_v2.zip`, `EMSR696_AOI03_GRA_PRODUCT_v2.zip`, `EMSR696_AOI04_GRA_PRODUCT_v1.zip`, `EMSR696_AOI05_GRA_PRODUCT_v1.zip`, `EMSR696_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,742; `transportationP` 6; `transportationA` 1
- `product_type`: `GRA` 1,749
- `notation`: `Not Applicable` 1,749
- `det_method`: `Photo-interpretation` 1,749
- `damage_gra`: `Possibly damaged` 1,271; `Damaged` 254; `Destroyed` 224
- `obj_type`: `211-Highways, Streets and Roads` 1,721; `214-Bridges, Elevated Highways, Tunnels and Subways` 25; `212-Railways` 2; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `21122-Local Road` 1,588; `21120-Primary Road` 41; `2111-Highways` 39; `21124-Cart Track` 31; `2141-Bridges and elevated highways` 25; `21121-Secondary Road` 20; `21123-No Driveway` 2; `2121-Long-distance railways` 2; `21510-Harbours` 1
- `dmg_src_name`: `Pleiades-1A-1B` 824; `GeoEye-1` 464; `WorldView-2` 460; `Other` 1
- `or_src_name`: `Open Street Map` 1,595; `WorldView-2` 75; `Not Applicable` 48; `Pleiades-1A-1B` 18; `ESRI World Imagery` 9; `GeoEye-1` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-transportation/emsr696-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR696](../README.md).
- AOI outlines: `aoi_number` joins [emsr696-analysis-extent](../emsr696-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
