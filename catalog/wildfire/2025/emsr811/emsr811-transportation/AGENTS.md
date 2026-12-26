# emsr811-transportation: agent guide

EMSR811, Wildfire in Latakia, Syria (Syria), activated 2025-07-07. AOIs: 01 Turkmen Mountain.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR811_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,390
- `product_type`: `GRA` 1,390
- `notation`: `Not Applicable` 1,390
- `det_method`: `Photo-interpretation` 1,390
- `damage_gra`: `No visible damage` 1,390
- `obj_type`: `211-Highways, Streets and Roads` 1,390
- `info`: `21124-Cart Track` 893; `21122-Local Road` 474; `21121-Secondary Road` 19; `21120-Primary Road` 4
- `dmg_src_name`: `GeoEye-1` 1,390
- `or_src_name`: `Open Street Map` 1,390

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-transportation/emsr811-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR811](../README.md).
- AOI outlines: `aoi_number` joins [emsr811-analysis-extent](../emsr811-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
