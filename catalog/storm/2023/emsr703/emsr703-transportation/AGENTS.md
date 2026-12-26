# emsr703-transportation: agent guide

EMSR703, Tropical cyclone OTIS-23 in Acapulco, Mexico (Mexico), activated 2023-10-26. AOIs: 01 Acapulco Coast, 02 Acapulco Inland.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR703_AOI01_GRA_MONIT01_v2.zip`, `EMSR703_AOI01_GRA_PRODUCT_v1.zip`, `EMSR703_AOI02_GRA_MONIT01_v2.zip`, `EMSR703_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,244; `transportationP` 20
- `product_type`: `GRA` 1,264
- `notation`: `Not Applicable` 1,264
- `det_method`: `Photo-interpretation` 1,264
- `damage_gra`: `Damaged` 762; `Possibly damaged` 357; `Destroyed` 145
- `obj_type`: `211-Highways, Streets and Roads` 1,244; `214-Bridges, Elevated Highways, Tunnels and Subways` 20
- `info`: `21122-Local Road` 1,136; `21124-Cart Track` 90; `2141-Bridges and elevated highways` 20; `21120-Primary Road` 12; `21123-No Driveway` 6
- `dmg_src_name`: `Pleiades Neo` 1,228; `WorldView-3` 36
- `or_src_name`: `Open Street Map` 1,248; `ESRI World Imagery` 16

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-transportation/emsr703-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR703](../README.md).
- AOI outlines: `aoi_number` joins [emsr703-analysis-extent](../emsr703-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
