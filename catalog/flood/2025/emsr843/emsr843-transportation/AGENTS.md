# emsr843-transportation: agent guide

EMSR843, Flood in Italy (Italy), activated 2025-09-22. AOIs: 02 Blevio.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR843_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 834
- `product_type`: `GRA` 834
- `notation`: `Not Applicable` 834
- `det_method`: `Photo-interpretation` 834
- `damage_gra`: `No visible damage` 818; `Damaged` 7; `Destroyed` 6; `Possibly damaged` 3
- `obj_type`: `211-Highways, Streets and Roads` 833; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 1
- `info`: `21122-Local Road` 547; `21124-Cart Track` 188; `21121-Secondary Road` 47; `21120-Primary Road` 42; `2111-Highways` 9; `21510-Harbours` 1
- `dmg_src_name`: `GeoEye-1` 834
- `or_src_name`: `Open Street Map` 834

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-transportation/emsr843-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR843](../README.md).
- AOI outlines: `aoi_number` joins [emsr843-analysis-extent](../emsr843-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
