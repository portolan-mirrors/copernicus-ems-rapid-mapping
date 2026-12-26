# emsr924-transportation: agent guide

EMSR924, Wildfire in Friuli, Italy (Italy), activated 2026-08-16. AOIs: 01 Tolmezzo.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR924_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,324
- `product_type`: `GRA` 3,324
- `notation`: `Not Applicable` 3,324
- `det_method`: `Not Applicable` 3,324
- `damage_gra`: `No visible damage` 3,324
- `obj_type`: `211-Highways, Streets and Roads` 3,295; `212-Railways` 29
- `info`: `21122-Local Road` 1,562; `21124-Cart Track` 1,279; `21120-Primary Road` 182; `2111-Highways` 148; `21121-Secondary Road` 124; `2121-Long-distance railways` 29
- `dmg_src_name`: `Legion` 3,324
- `or_src_name`: `Open Street Map` 3,324

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-transportation/emsr924-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR924](../README.md).
- AOI outlines: `aoi_number` joins [emsr924-analysis-extent](../emsr924-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
