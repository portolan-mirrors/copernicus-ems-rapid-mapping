# emsr808-transportation: agent guide

EMSR808, Storm in Gironde Coast, France (France), activated 2025-06-27. AOIs: 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR808_AOI03_GRA_PRODUCT_v1.zip`, `EMSR808_AOI04_GRA_PRODUCT_v1.zip`, `EMSR808_AOI05_GRA_PRODUCT_v1.zip`, `EMSR808_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 14,930
- `product_type`: `GRA` 14,930
- `notation`: `Not Applicable` 14,930
- `det_method`: `Not Applicable` 13,235; `Photo-interpretation` 1,695
- `damage_gra`: `Not Analysed` 13,235; `No visible damage` 1,695
- `obj_type`: `211-Highways, Streets and Roads` 14,823; `212-Railways` 70; `213-Airfield` 29; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 8
- `info`: `21122-Local Road` 11,007; `21124-Cart Track` 2,320; `21121-Secondary Road` 1,175; `21120-Primary Road` 223; `2111-Highways` 98; `2121-Long-distance railways` 70; `2130-Airfield runways` 29; `21510-Harbours` 8
- `dmg_src_name`: `Pleiades Neo` 12,700; `GeoEye-1` 930; `Legion` 765; `Not Applicable` 535
- `or_src_name`: `Open Street Map` 14,930

`damage_gra` = `Not Analysed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-transportation/emsr808-transportation.parquet')
WHERE "damage_gra" = 'Not Analysed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR808](../README.md).
- AOI outlines: `aoi_number` joins [emsr808-analysis-extent](../emsr808-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
