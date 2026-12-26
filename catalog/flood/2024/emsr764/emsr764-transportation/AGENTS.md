# emsr764-transportation: agent guide

EMSR764, Flood in Lower Austria, Austria (Austria), activated 2024-09-22. AOIs: 01 Mank, 02 Lilienfeld, 03 Gaming, 04 Frankenfels.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR764_AOI01_GRA_PRODUCT_v1.zip`, `EMSR764_AOI02_GRA_PRODUCT_v2.zip`, `EMSR764_AOI03_GRA_PRODUCT_v2.zip`, `EMSR764_AOI04_GRA_MONIT01_v1.zip`, `EMSR764_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 94; `transportationP` 4
- `product_type`: `GRA` 98
- `notation`: `Not Applicable` 98
- `det_method`: `Photo-interpretation` 98
- `damage_gra`: `Possibly damaged` 67; `Damaged` 21; `Destroyed` 10
- `obj_type`: `211-Highways, Streets and Roads` 88; `212-Railways` 6; `214-Bridges, Elevated Highways, Tunnels and Subways` 4
- `info`: `21124-Cart Track` 49; `21122-Local Road` 27; `21123-No Driveway` 8; `2121-Long-distance railways` 6; `21120-Primary Road` 4; `997-Not Applicable` 4
- `dmg_src_name`: `WorldView-3` 89; `Pleiades-1A-1B` 9
- `or_src_name`: `Open Street Map` 94; `PlanetScope` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-transportation/emsr764-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR764](../README.md).
- AOI outlines: `aoi_number` joins [emsr764-analysis-extent](../emsr764-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
