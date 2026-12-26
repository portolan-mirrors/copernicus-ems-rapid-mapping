# emsr817-transportation: agent guide

EMSR817, Wildfires in Castilla y Leon Spain (Spain), activated 2025-07-24. AOIs: 01 Navaluenga.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR817_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 425
- `product_type`: `GRA` 425
- `notation`: `Not Applicable` 425
- `det_method`: `Not Applicable` 425
- `damage_gra`: `No visible damage` 425
- `obj_type`: `211-Highways, Streets and Roads` 425
- `info`: `21122-Local Road` 237; `21124-Cart Track` 180; `21121-Secondary Road` 8
- `dmg_src_name`: `Pleiades-1A-1B` 425
- `or_src_name`: `Open Street Map` 425

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr817/emsr817-transportation/emsr817-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR817](../README.md).
- AOI outlines: `aoi_number` joins [emsr817-analysis-extent](../emsr817-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
