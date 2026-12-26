# emsr705-transportation: agent guide

EMSR705, Flood in Tuscany region, Italy (Italy), activated 2023-11-03. AOIs: 04 Quarrata, 06 Montemurlo.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR705_AOI04_GRA_PRODUCT_v1.zip`, `EMSR705_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 183; `transportationP` 1
- `product_type`: `GRA` 184
- `notation`: `Not Applicable` 184
- `det_method`: `Photo-interpretation` 184
- `damage_gra`: `Possibly damaged` 139; `Damaged` 37; `Destroyed` 8
- `obj_type`: `211-Highways, Streets and Roads` 177; `212-Railways` 6; `214-Bridges, Elevated Highways, Tunnels and Subways` 1
- `info`: `21124-Cart Track` 90; `21122-Local Road` 75; `21121-Secondary Road` 11; `2121-Long-distance railways` 6; `2141-Bridges and elevated highways` 1; `21120-Primary Road` 1
- `dmg_src_name`: `Pleiades-1A-1B` 184
- `or_src_name`: `Open Street Map` 166; `ESRI World Imagery` 18

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-transportation/emsr705-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR705](../README.md).
- AOI outlines: `aoi_number` joins [emsr705-analysis-extent](../emsr705-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
