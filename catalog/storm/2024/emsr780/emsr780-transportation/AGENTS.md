# emsr780-transportation: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI02_GRA_PRODUCT_v1.zip`, `EMSR780_AOI03_GRA_PRODUCT_v1.zip`, `EMSR780_AOI04_GRA_PRODUCT_v1.zip`, `EMSR780_AOI05_GRA_PRODUCT_v1.zip`, `EMSR780_AOI06_GRA_PRODUCT_v1.zip`, `EMSR780_AOI07_GRA_PRODUCT_v1.zip`, `EMSR780_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,126
- `product_type`: `GRA` 4,126
- `notation`: `Not Applicable` 4,126
- `det_method`: `Photo-interpretation` 4,126
- `damage_gra`: `No visible damage` 2,595; `Possibly damaged` 1,215; `Damaged` 199; `Not Analysed` 64; `Destroyed` 53
- `obj_type`: `211-Highways, Streets and Roads` 4,100; `213-Airfield` 22; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 4
- `info`: `21122-Local Road` 3,193; `21124-Cart Track` 372; `21120-Primary Road` 339; `21121-Secondary Road` 104; `21123-No Driveway` 92; `2130-Airfield runways` 22; `21511-Berthing Structure` 4
- `dmg_src_name`: `Pleiades-1A-1B` 2,620; `Pleiades Neo` 1,497; `Not Applicable` 9
- `or_src_name`: `Open Street Map` 4,122; `GeoEye-1` 4

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-transportation/emsr780-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- AOI outlines: `aoi_number` joins [emsr780-analysis-extent](../emsr780-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
