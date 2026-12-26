# emsr836-transportation: agent guide

EMSR836, Wildfires in Montenegro (Montenegro), activated 2025-08-15. AOIs: 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR836_AOI01_GRA_PRODUCT_v2.zip`, `EMSR836_AOI02_GRA_PRODUCT_v1.zip`, `EMSR836_AOI03_GRA_PRODUCT_v1.zip`, `EMSR836_AOI04_GRA_PRODUCT_v2.zip`, `EMSR836_AOI05_GRA_PRODUCT_v1.zip`, `EMSR836_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,407
- `product_type`: `GRA` 4,407
- `notation`: `Not Applicable` 4,407
- `det_method`: `Photo-interpretation` 4,140; `Not Applicable` 267
- `damage_gra`: `No visible damage` 4,353; `Possibly damaged` 26; `Not Analysed` 24; `Damaged` 4
- `obj_type`: `211-Highways, Streets and Roads` 4,295; `212-Railways` 112
- `info`: `21122-Local Road` 3,147; `21124-Cart Track` 573; `21120-Primary Road` 357; `21121-Secondary Road` 136; `2121-Long-distance railways` 112; `2111-Highways` 82
- `dmg_src_name`: `SPOT-6-7` 3,238; `GeoEye-1` 844; `Legion` 325
- `or_src_name`: `Open Street Map` 4,082; `ESRI World Imagery` 325

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-transportation/emsr836-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR836](../README.md).
- AOI outlines: `aoi_number` joins [emsr836-analysis-extent](../emsr836-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
