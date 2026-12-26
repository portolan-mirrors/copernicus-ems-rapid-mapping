# emsr913-transportation: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,545
- `product_type`: `GRA` 2,545
- `notation`: `Not Applicable` 2,545
- `det_method`: `Photo-interpretation` 2,545
- `damage_gra`: `No visible damage` 2,545
- `obj_type`: `211-Highways, Streets and Roads` 2,530; `212-Railways` 13; `213-Airfield` 2
- `info`: `21122-Local Road` 1,248; `21124-Cart Track` 1,055; `21121-Secondary Road` 100; `21120-Primary Road` 74; `2111-Highways` 53; `2121-Long-distance railways` 13; `2130-Airfield runways` 2
- `dmg_src_name`: `WorldView-3` 2,545
- `or_src_name`: `Open Street Map` 2,545

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-transportation/emsr913-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- AOI outlines: `aoi_number` joins [emsr913-analysis-extent](../emsr913-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
