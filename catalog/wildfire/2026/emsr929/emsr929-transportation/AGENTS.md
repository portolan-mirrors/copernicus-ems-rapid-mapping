# emsr929-transportation: agent guide

EMSR929, Wildfire in Trapezitsa Mountain, Greece (Greece), activated 2026-09-06. AOIs: 01 Konitsa.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR929_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 327
- `product_type`: `GRA` 327
- `notation`: `Not Applicable` 327
- `det_method`: `Photo-interpretation` 327
- `damage_gra`: `No visible damage` 327
- `obj_type`: `211-Highways, Streets and Roads` 327
- `info`: `21122-Local Road` 258; `21124-Cart Track` 47; `21120-Primary Road` 11; `21121-Secondary Road` 11
- `dmg_src_name`: `Legion` 327
- `or_src_name`: `Open Street Map` 327

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr929/emsr929-transportation/emsr929-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR929](../README.md).
- AOI outlines: `aoi_number` joins [emsr929-analysis-extent](../emsr929-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
