# emsr908-transportation: agent guide

EMSR908, Wildfires in Castilla y Leon, Spain and Norte, Portugal (Spain, Portugal), activated 2026-07-30. AOIs: 01 Fermoselle.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR908_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,057
- `product_type`: `GRA` 5,057
- `notation`: `Not Applicable` 5,057
- `det_method`: `Photo-interpretation` 5,057
- `damage_gra`: `No visible damage` 5,057
- `obj_type`: `211-Highways, Streets and Roads` 5,045; `212-Railways` 12
- `info`: `21124-Cart Track` 3,244; `21122-Local Road` 1,673; `21120-Primary Road` 73; `21121-Secondary Road` 40; `2111-Highways` 15; `2121-Long-distance railways` 12
- `dmg_src_name`: `SPOT-6-7` 5,057
- `or_src_name`: `Open Street Map` 5,057

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-transportation/emsr908-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR908](../README.md).
- AOI outlines: `aoi_number` joins [emsr908-analysis-extent](../emsr908-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
