# emsr720-transportation: agent guide

EMSR720, Flood in Rio Grande Do Sul State, Brazil (Brazil), activated 2024-05-03. AOIs: 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR720_AOI01_GRA_MONIT01_v1.zip`, `EMSR720_AOI01_GRA_PRODUCT_v1.zip`, `EMSR720_AOI02_GRA_PRODUCT_v1.zip`, `EMSR720_AOI03_GRA_PRODUCT_v1.zip`, `EMSR720_AOI04_GRA_MONIT01_v1.zip`, `EMSR720_AOI04_GRA_PRODUCT_v1.zip`, `EMSR720_AOI05_GRA_MONIT01_v3.zip`, `EMSR720_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,081; `transportationP` 1
- `product_type`: `GRA` 1,082
- `notation`: `Not Applicable` 1,082
- `det_method`: `Photo-interpretation` 1,082
- `damage_gra`: `Possibly damaged` 492; `Damaged` 301; `Destroyed` 289
- `obj_type`: `211-Highways, Streets and Roads` 1,035; `212-Railways` 42; `214-Bridges, Elevated Highways, Tunnels and Subways` 5
- `info`: `21122-Local Road` 424; `21124-Cart Track` 417; `21120-Primary Road` 127; `2121-Long-distance railways` 42; `21123-No Driveway` 38; `21121-Secondary Road` 29; `2141-Bridges and elevated highways` 5
- `dmg_src_name`: `Pleiades Neo` 790; `WorldView-3` 148; `GeoEye-1` 144
- `or_src_name`: `Open Street Map` 1,076; `ESRI World Imagery` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-transportation/emsr720-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR720](../README.md).
- AOI outlines: `aoi_number` joins [emsr720-analysis-extent](../emsr720-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
