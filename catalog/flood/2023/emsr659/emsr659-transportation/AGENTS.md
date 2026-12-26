# emsr659-transportation: agent guide

EMSR659, Flood in Emilia-Romagna, Italy (Italy), activated 2023-05-03. AOIs: 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR659_AOI01_GRA_PRODUCT_v2.zip`, `EMSR659_AOI02_GRA_PRODUCT_v2.zip`, `EMSR659_AOI03_GRA_PRODUCT_v1.zip`, `EMSR659_AOI04_GRA_PRODUCT_v1.zip`, `EMSR659_AOI05_GRA_PRODUCT_v2.zip`, `EMSR659_AOI06_GRA_PRODUCT_v1.zip`, `EMSR659_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 272
- `product_type`: `GRA` 272
- `notation`: `Not Applicable` 272
- `det_method`: `Photo-interpretation` 254; `Not Applicable` 18
- `damage_gra`: `Possibly damaged` 220; `Damaged` 46; `Destroyed` 6
- `obj_type`: `211-Highways, Streets and Roads` 267; `212-Railways` 4; `213-Airfield` 1
- `info`: `21124-Cart Track` 187; `21122-Local Road` 59; `21121-Secondary Road` 17; `21120-Primary Road` 4; `2121-Long-distance railways` 4; `2130-Airfield runways` 1
- `dmg_src_name`: `Aerial Imagery` 227; `Pleiades-1A-1B` 27; `Not Applicable` 18
- `or_src_name`: `Open Street Map` 238; `ESRI World Imagery` 34

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-transportation/emsr659-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR659](../README.md).
- AOI outlines: `aoi_number` joins [emsr659-analysis-extent](../emsr659-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
