# emsr894-transportation: agent guide

EMSR894, Wildfire in Fontainebleau, France (France), activated 2026-07-13. AOIs: 01 Fontainebleau.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR894_AOI01_GRA_MONIT01_v1.zip`, `EMSR894_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 7,302
- `product_type`: `GRA` 7,302
- `notation`: `Not Applicable` 7,302
- `det_method`: `Automatic extraction` 6,239; `Not Applicable` 559; `Photo-interpretation` 504
- `damage_gra`: `No visible damage` 5,905; `Possibly damaged` 837; `Not Analysed` 560
- `obj_type`: `211-Highways, Streets and Roads` 7,302
- `info`: `21124-Cart Track` 3,544; `21122-Local Road` 2,086; `21123-No Driveway` 1,268; `21120-Primary Road` 206; `21121-Secondary Road` 134; `2111-Highways` 64
- `dmg_src_name`: `Legion` 6,742; `Not Applicable` 560
- `or_src_name`: `Open Street Map` 7,302

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-transportation/emsr894-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR894](../README.md).
- AOI outlines: `aoi_number` joins [emsr894-analysis-extent](../emsr894-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
