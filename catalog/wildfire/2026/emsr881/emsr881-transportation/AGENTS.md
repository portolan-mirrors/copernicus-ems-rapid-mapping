# emsr881-transportation: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,016
- `product_type`: `GRA` 1,016
- `notation`: `Not Applicable` 1,016
- `det_method`: `Photo-interpretation` 1,016
- `damage_gra`: `No visible damage` 1,016
- `obj_type`: `211-Highways, Streets and Roads` 998; `212-Railways` 18
- `info`: `21122-Local Road` 673; `21124-Cart Track` 224; `21120-Primary Road` 55; `2111-Highways` 46; `2121-Long-distance railways` 18
- `dmg_src_name`: `Legion` 1,016
- `or_src_name`: `Open Street Map` 1,016

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-transportation/emsr881-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- AOI outlines: `aoi_number` joins [emsr881-analysis-extent](../emsr881-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
