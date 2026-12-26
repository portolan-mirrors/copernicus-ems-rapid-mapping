# emsr770-transportation: agent guide

EMSR770, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2024-10-04. AOIs: 01 Konjic, 02 Jablanica, 03 Bakovici.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR770_AOI01_GRA_PRODUCT_v2.zip`, `EMSR770_AOI02_GRA_MONIT01_v1.zip`, `EMSR770_AOI02_GRA_MONIT02_v2.zip`, `EMSR770_AOI02_GRA_PRODUCT_v1.zip`, `EMSR770_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 265
- `product_type`: `GRA` 265
- `notation`: `Not Applicable` 265
- `det_method`: `Photo-interpretation` 265
- `damage_gra`: `Possibly damaged` 116; `Destroyed` 95; `Damaged` 54
- `obj_type`: `211-Highways, Streets and Roads` 253; `212-Railways` 12
- `info`: `21122-Local Road` 83; `21124-Cart Track` 79; `21120-Primary Road` 79; `2121-Long-distance railways` 12; `21123-No Driveway` 9; `21121-Secondary Road` 3
- `dmg_src_name`: `Pleiades-1A-1B` 230; `SPOT-6-7` 35
- `or_src_name`: `Open Street Map` 265

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-transportation/emsr770-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR770](../README.md).
- AOI outlines: `aoi_number` joins [emsr770-analysis-extent](../emsr770-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
