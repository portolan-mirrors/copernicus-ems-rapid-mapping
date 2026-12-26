# emsr872-transportation: agent guide

EMSR872, Tropical Cyclone Sinlaku in Micronesia (Micronesia), activated 2026-04-21. AOIs: 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR872_AOI01_GRA_PRODUCT_v2.zip`, `EMSR872_AOI02_GRA_PRODUCT_v1.zip`, `EMSR872_AOI03_GRA_PRODUCT_v2.zip`, `EMSR872_AOI04_GRA_PRODUCT_v1.zip`, `EMSR872_AOI05_GRA_PRODUCT_v1.zip`, `EMSR872_AOI06_GRA_PRODUCT_v2.zip`, `EMSR872_AOI07_GRA_PRODUCT_v2.zip`, `EMSR872_AOI08_GRA_PRODUCT_v3.zip`, `EMSR872_AOI09_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `transportationL` 394
- `product_type`: `GRA` 394
- `notation`: `Not Applicable` 394
- `det_method`: `Photo-interpretation` 394
- `damage_gra`: `No visible damage` 366; `Not Analysed` 15; `Possibly damaged` 13
- `obj_type`: `211-Highways, Streets and Roads` 391; `213-Airfield` 3
- `info`: `21122-Local Road` 301; `21124-Cart Track` 86; `21120-Primary Road` 4; `2130-Airfield runways` 3
- `dmg_src_name`: `WorldView-3` 354; `WorldView-2` 39; `Legion` 1
- `or_src_name`: `Open Street Map` 394

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-transportation/emsr872-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR872](../README.md).
- AOI outlines: `aoi_number` joins [emsr872-analysis-extent](../emsr872-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
