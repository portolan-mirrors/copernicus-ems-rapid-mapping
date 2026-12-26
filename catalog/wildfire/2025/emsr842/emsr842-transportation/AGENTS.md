# emsr842-transportation: agent guide

EMSR842, Wildfire in Spain and Portugal (Spain), activated 2025-09-19. AOIs: 01 Zamora, 02 Pendilla de Arbas.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR842_AOI01_GRA_PRODUCT_v1.zip`, `EMSR842_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 354
- `product_type`: `GRA` 354
- `notation`: `Not Applicable` 354
- `det_method`: `Not Applicable` 196; `Photo-interpretation` 158
- `damage_gra`: `No visible damage` 333; `Not Analysed` 11; `Damaged` 5; `Possibly damaged` 5
- `obj_type`: `211-Highways, Streets and Roads` 343; `212-Railways` 11
- `info`: `21124-Cart Track` 197; `21122-Local Road` 110; `2111-Highways` 36; `2121-Long-distance railways` 11
- `dmg_src_name`: `Pleiades-1A-1B` 196; `GeoSat-2` 158
- `or_src_name`: `Open Street Map` 354

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-transportation/emsr842-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR842](../README.md).
- AOI outlines: `aoi_number` joins [emsr842-analysis-extent](../emsr842-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
