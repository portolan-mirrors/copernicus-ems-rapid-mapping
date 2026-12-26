# emsr935-transportation: agent guide

EMSR935, Flood in Alicante-Valencia Regions, Spain (Spain), activated 2026-10-19. AOIs: 02 Gandia.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR935_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 6,182
- `product_type`: `GRA` 6,182
- `notation`: `Not Applicable` 6,182
- `det_method`: `Photo-interpretation` 6,182
- `damage_gra`: `No visible damage` 6,008; `Possibly damaged` 174
- `obj_type`: `211-Highways, Streets and Roads` 6,158; `212-Railways` 24
- `info`: `21122-Local Road` 4,486; `21124-Cart Track` 1,000; `21121-Secondary Road` 278; `21120-Primary Road` 199; `2111-Highways` 195; `2121-Long-distance railways` 24
- `dmg_src_name`: `GeoEye-1` 5,662; `SPOT-6-7` 520
- `or_src_name`: `Open Street Map` 6,182

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-transportation/emsr935-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR935](../README.md).
- AOI outlines: `aoi_number` joins [emsr935-analysis-extent](../emsr935-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
