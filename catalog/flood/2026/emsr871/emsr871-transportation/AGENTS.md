# emsr871-transportation: agent guide

EMSR871, Flood in Abruzzo, Molise and Basilicata regions, Italy (Italy), activated 2026-04-01. AOIs: 01 Romualdi, 04 Pisticci.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR871_AOI01_GRA_PRODUCT_v1.zip`, `EMSR871_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,129
- `product_type`: `GRA` 1,129
- `notation`: `Not Applicable` 1,129
- `det_method`: `Photo-interpretation` 1,129
- `damage_gra`: `No visible damage` 1,104; `Possibly damaged` 23; `Damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 1,096; `212-Railways` 32; `213-Airfield` 1
- `info`: `21122-Local Road` 688; `21124-Cart Track` 180; `2111-Highways` 159; `21121-Secondary Road` 36; `21120-Primary Road` 33; `2121-Long-distance railways` 32; `2130-Airfield runways` 1
- `dmg_src_name`: `Not Applicable` 887; `WorldView-3` 239; `Legion` 3
- `or_src_name`: `Open Street Map` 1,126; `ESRI World Imagery` 3

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-transportation/emsr871-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR871](../README.md).
- AOI outlines: `aoi_number` joins [emsr871-analysis-extent](../emsr871-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
