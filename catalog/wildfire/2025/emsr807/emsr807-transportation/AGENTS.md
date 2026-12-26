# emsr807-transportation: agent guide

EMSR807, Wildfire in Greece (Greece), activated 2025-06-26. AOIs: 01 Thymari.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR807_AOI01_GRA_MONIT01_v2.zip`, `EMSR807_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,561
- `product_type`: `GRA` 1,561
- `notation`: `Not Applicable` 1,561
- `det_method`: `Photo-interpretation` 1,561
- `damage_gra`: `No visible damage` 1,561
- `obj_type`: `211-Highways, Streets and Roads` 1,531; `212-Railways` 30
- `info`: `21122-Local Road` 911; `21124-Cart Track` 318; `21120-Primary Road` 289; `2121-Long-distance railways` 30; `2111-Highways` 13
- `dmg_src_name`: `SPOT-6-7` 1,185; `GeoEye-1` 376
- `or_src_name`: `Open Street Map` 1,548; `WorldView-3` 13

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-transportation/emsr807-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR807](../README.md).
- AOI outlines: `aoi_number` joins [emsr807-analysis-extent](../emsr807-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
