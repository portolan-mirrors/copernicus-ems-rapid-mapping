# emsr916-transportation: agent guide

EMSR916, Earthquake in Colombia (Colombia), activated 2026-08-10. AOIs: 01 Northern Cali, 02 Pereira, 03 Cali Center, 04 Quibdo Centre, 05 Istmina, 06 Buenaventura.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR916_AOI01_GRA_PRODUCT_v2.zip`, `EMSR916_AOI02_GRA_PRODUCT_v1.zip`, `EMSR916_AOI03_GRA_PRODUCT_v1.zip`, `EMSR916_AOI04_GRA_PRODUCT_v1.zip`, `EMSR916_AOI05_GRA_PRODUCT_v1.zip`, `EMSR916_AOI06_GRA_MONIT01_v2.zip`, `EMSR916_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 13,299
- `product_type`: `GRA` 13,299
- `notation`: `Not Applicable` 13,299
- `det_method`: `Photo-interpretation` 11,628; `Not Applicable` 1,671
- `damage_gra`: `No visible damage` 11,589; `Not Analysed` 1,684; `Damaged` 26
- `obj_type`: `211-Highways, Streets and Roads` 13,191; `212-Railways` 86; `213-Airfield` 20; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 2
- `info`: `21122-Local Road` 11,170; `21121-Secondary Road` 987; `21120-Primary Road` 750; `2111-Highways` 148; `21124-Cart Track` 136; `2121-Long-distance railways` 86; `2130-Airfield runways` 20; `21510-Harbours` 2
- `dmg_src_name`: `Pleiades-1A-1B` 7,234; `Pleiades Neo` 5,763; `SkySat` 302
- `or_src_name`: `Open Street Map` 13,016; `Pleiades-1A-1B` 283

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-transportation/emsr916-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR916](../README.md).
- AOI outlines: `aoi_number` joins [emsr916-analysis-extent](../emsr916-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
