# emsr810-transportation: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,173
- `product_type`: `GRA` 1,173
- `notation`: `Not Applicable` 1,173
- `det_method`: `Photo-interpretation` 1,173
- `damage_gra`: `No visible damage` 1,105; `Possibly damaged` 68
- `obj_type`: `211-Highways, Streets and Roads` 1,044; `212-Railways` 129
- `info`: `21124-Cart Track` 555; `21122-Local Road` 404; `2121-Long-distance railways` 129; `21121-Secondary Road` 47; `21120-Primary Road` 38
- `dmg_src_name`: `Pleiades-1A-1B` 1,173
- `or_src_name`: `Open Street Map` 1,173

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-transportation/emsr810-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- AOI outlines: `aoi_number` joins [emsr810-analysis-extent](../emsr810-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
