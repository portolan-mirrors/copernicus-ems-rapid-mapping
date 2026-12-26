# emsr890-transportation: agent guide

EMSR890, Wildfire in Diois, France (France), activated 2026-07-07. AOIs: 01 Die.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR890_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,558
- `product_type`: `GRA` 1,558
- `notation`: `Not Applicable` 1,558
- `det_method`: `Photo-interpretation` 1,558
- `damage_gra`: `No visible damage` 1,558
- `obj_type`: `211-Highways, Streets and Roads` 1,521; `212-Railways` 37
- `info`: `21122-Local Road` 732; `21124-Cart Track` 635; `21120-Primary Road` 136; `2121-Long-distance railways` 37; `21121-Secondary Road` 18
- `dmg_src_name`: `Legion` 1,558
- `or_src_name`: `Open Street Map` 1,558

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-transportation/emsr890-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR890](../README.md).
- AOI outlines: `aoi_number` joins [emsr890-analysis-extent](../emsr890-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
