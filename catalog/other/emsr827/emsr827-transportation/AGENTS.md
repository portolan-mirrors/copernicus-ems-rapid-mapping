# emsr827-transportation: agent guide

EMSR827, Public Event in Bavaria, Germany (Germany), activated 2025-08-08. AOIs: 01 Sinbronn.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR827_AOI01_GRA_MONIT01_v1.zip`, `EMSR827_AOI01_GRA_MONIT02_v1.zip`, `EMSR827_AOI01_GRA_MONIT03_v1.zip`, `EMSR827_AOI01_GRA_MONIT04_v1.zip`, `EMSR827_AOI01_GRA_MONIT05_v1.zip`, `EMSR827_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,369
- `product_type`: `GRA` 4,369
- `notation`: `Not Applicable` 4,369
- `det_method`: `Photo-interpretation` 4,369
- `damage_gra`: `No visible damage` 4,369
- `obj_type`: `211-Highways, Streets and Roads` 4,357; `213-Airfield` 12
- `info`: `21124-Cart Track` 3,144; `21122-Local Road` 899; `21121-Secondary Road` 248; `21120-Primary Road` 66; `2130-Airfield runways` 12
- `dmg_src_name`: `Pleiades Neo` 1,864; `WorldView-3` 852; `WorldView-2` 852; `Legion` 801
- `or_src_name`: `Open Street Map` 1,839; `WorldView-3` 717; `WorldView-2` 717; `Legion` 567; `Pleiades Neo` 529

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr827/emsr827-transportation/emsr827-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR827](../README.md).
- AOI outlines: `aoi_number` joins [emsr827-analysis-extent](../emsr827-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
