# emsr917-transportation: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 02 Kruje.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,110
- `product_type`: `GRA` 1,110
- `notation`: `Not Applicable` 1,110
- `det_method`: `Photo-interpretation` 1,110
- `damage_gra`: `No visible damage` 1,110
- `obj_type`: `211-Highways, Streets and Roads` 1,107; `212-Railways` 3
- `info`: `21122-Local Road` 896; `21124-Cart Track` 195; `21121-Secondary Road` 14; `2121-Long-distance railways` 3; `21120-Primary Road` 2
- `dmg_src_name`: `Legion` 1,110
- `or_src_name`: `Open Street Map` 1,110

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-transportation/emsr917-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- AOI outlines: `aoi_number` joins [emsr917-analysis-extent](../emsr917-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
