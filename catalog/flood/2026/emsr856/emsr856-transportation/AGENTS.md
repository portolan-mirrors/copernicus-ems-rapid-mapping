# emsr856-transportation: agent guide

EMSR856, Flood in  Albania and Montenegro (Albania, Montenegro), activated 2026-01-09. AOIs: 03 Balldren, 04 Fusje-Mamurrass, 06 Bishan, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR856_AOI03_GRA_PRODUCT_v1.zip`, `EMSR856_AOI04_GRA_PRODUCT_v1.zip`, `EMSR856_AOI06_GRA_PRODUCT_v1.zip`, `EMSR856_AOI09_GRA_PRODUCT_v1.zip`, `EMSR856_AOI10_GRA_PRODUCT_v1.zip`, `EMSR856_AOI11_GRA_PRODUCT_v1.zip`, `EMSR856_AOI12_GRA_PRODUCT_v1.zip`, `EMSR856_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 13,304
- `product_type`: `GRA` 13,304
- `notation`: `Not Applicable` 13,304
- `det_method`: `Photo-interpretation` 10,217; `Automatic extraction` 1,764; `Not Applicable` 1,323
- `damage_gra`: `No visible damage` 12,185; `Possibly damaged` 941; `Not Analysed` 157; `Damaged` 21
- `obj_type`: `211-Highways, Streets and Roads` 13,212; `212-Railways` 56; `213-Airfield` 35; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 1
- `info`: `21122-Local Road` 10,064; `21124-Cart Track` 2,015; `21120-Primary Road` 648; `2111-Highways` 254; `21121-Secondary Road` 229; `2121-Long-distance railways` 56; `2130-Airfield runways` 35; `21110-Toll` 1; `2112-Streets and roads` 1; `21510-Harbours` 1
- `dmg_src_name`: `WorldView-2` 10,762; `Pleiades-1A-1B` 1,288; `Legion` 1,254
- `or_src_name`: `Open Street Map` 13,304

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-transportation/emsr856-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR856](../README.md).
- AOI outlines: `aoi_number` joins [emsr856-analysis-extent](../emsr856-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
