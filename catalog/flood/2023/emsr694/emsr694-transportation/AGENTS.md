# emsr694-transportation: agent guide

EMSR694, Flood in Spain (Spain), activated 2023-09-07. AOIs: 02 Calalberche, 03 El Alamo.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR694_AOI02_GRA_PRODUCT_v1.zip`, `EMSR694_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 109; `transportationP` 4
- `product_type`: `GRA` 113
- `notation`: `Not Applicable` 113
- `det_method`: `Photo-interpretation` 113
- `damage_gra`: `Destroyed` 45; `Damaged` 36; `Possibly damaged` 32
- `obj_type`: `211-Highways, Streets and Roads` 95; `214-Bridges, Elevated Highways, Tunnels and Subways` 11; `212-Railways` 7
- `info`: `21124-Cart Track` 67; `21122-Local Road` 24; `2141-Bridges and elevated highways` 11; `2121-Long-distance railways` 7; `21120-Primary Road` 2; `21121-Secondary Road` 1; `997-Not Applicable` 1
- `dmg_src_name`: `Pleiades-1A-1B` 113
- `or_src_name`: `Open Street Map` 91; `Pleiades-1A-1B` 16; `ESRI World Imagery` 6

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-transportation/emsr694-transportation.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR694](../README.md).
- AOI outlines: `aoi_number` joins [emsr694-analysis-extent](../emsr694-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
