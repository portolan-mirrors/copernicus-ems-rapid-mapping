# emsr914-transportation: agent guide

EMSR914, Wildfire in Serbia (Serbia), activated 2026-08-08. AOIs: 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR914_AOI02_GRA_PRODUCT_v1.zip`, `EMSR914_AOI03_GRA_PRODUCT_v1.zip`, `EMSR914_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,170
- `product_type`: `GRA` 1,170
- `notation`: `Not Applicable` 1,170
- `det_method`: `Photo-interpretation` 1,161; `Not Applicable` 9
- `damage_gra`: `No visible damage` 1,170
- `obj_type`: `211-Highways, Streets and Roads` 1,169; `212-Railways` 1
- `info`: `21124-Cart Track` 907; `21122-Local Road` 182; `21121-Secondary Road` 74; `21120-Primary Road` 6; `2121-Long-distance railways` 1
- `dmg_src_name`: `Legion` 840; `GeoSat-2` 330
- `or_src_name`: `Open Street Map` 1,170

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-transportation/emsr914-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR914](../README.md).
- AOI outlines: `aoi_number` joins [emsr914-analysis-extent](../emsr914-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
