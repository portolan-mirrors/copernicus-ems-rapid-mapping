# emsr826-transportation: agent guide

EMSR826, Wildfire in Spain (Spain), activated 2025-08-08. AOIs: 01 El Arenal.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR826_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 959
- `product_type`: `GRA` 959
- `notation`: `Not Applicable` 959
- `det_method`: `Photo-interpretation` 959
- `damage_gra`: `No visible damage` 959
- `obj_type`: `211-Highways, Streets and Roads` 959
- `info`: `21122-Local Road` 429; `21124-Cart Track` 426; `2111-Highways` 76; `21121-Secondary Road` 22; `21120-Primary Road` 6
- `dmg_src_name`: `Pleiades-1A-1B` 959
- `or_src_name`: `Open Street Map` 959

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr826/emsr826-transportation/emsr826-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR826](../README.md).
- AOI outlines: `aoi_number` joins [emsr826-analysis-extent](../emsr826-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
