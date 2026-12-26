# emsr859-transportation: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI01_GRA_PRODUCT_v3.zip`, `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI03_GRA_PRODUCT_v1.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 14,663
- `product_type`: `GRA` 14,663
- `notation`: `Not Applicable` 14,663
- `det_method`: `Photo-interpretation` 14,663
- `damage_gra`: `No visible damage` 14,629; `Not Analysed` 34
- `obj_type`: `211-Highways, Streets and Roads` 14,482; `212-Railways` 181
- `info`: `21122-Local Road` 7,361; `21124-Cart Track` 4,977; `21120-Primary Road` 1,023; `2111-Highways` 765; `21121-Secondary Road` 356; `2121-Long-distance railways` 181
- `dmg_src_name`: `SPOT-6-7` 11,490; `PlanetScope` 1,925; `Pleiades-1A-1B` 1,248
- `or_src_name`: `ESRI World Imagery` 9,848; `Open Street Map` 4,815

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-transportation/emsr859-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- AOI outlines: `aoi_number` joins [emsr859-analysis-extent](../emsr859-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
