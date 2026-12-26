# emsr750-transportation: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI01_GRA_PRODUCT_v1.zip`, `EMSR750_AOI02_GRA_MONIT01_v1.zip`, `EMSR750_AOI02_GRA_PRODUCT_v1.zip`, `EMSR750_AOI03_GRA_PRODUCT_v1.zip`, `EMSR750_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 109
- `product_type`: `GRA` 109
- `notation`: `Not Applicable` 109
- `det_method`: `Photo-interpretation` 109
- `damage_gra`: `Destroyed` 71; `Damaged` 25; `Possibly damaged` 13
- `obj_type`: `211-Highways, Streets and Roads` 109
- `info`: `21122-Local Road` 96; `21124-Cart Track` 12; `21121-Secondary Road` 1
- `dmg_src_name`: `Pleiades-1A-1B` 109
- `or_src_name`: `Pleiades-1A-1B` 58; `WorldView-3` 27; `Open Street Map` 24

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-transportation/emsr750-transportation.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- AOI outlines: `aoi_number` joins [emsr750-analysis-extent](../emsr750-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
