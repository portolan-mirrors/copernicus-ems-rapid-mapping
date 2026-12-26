# emsr799-transportation: agent guide

EMSR799, Flood in Bolivia (Bolivia), activated 2025-04-11. AOIs: 03 Rio Mamore.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR799_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,782
- `product_type`: `GRA` 2,782
- `notation`: `Not Applicable` 2,782
- `det_method`: `Photo-interpretation` 2,535; `Not Applicable` 247
- `damage_gra`: `No visible damage` 2,405; `Not Analysed` 221; `Possibly damaged` 156
- `obj_type`: `211-Highways, Streets and Roads` 2,775; `213-Airfield` 5; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 2
- `info`: `21122-Local Road` 2,263; `21124-Cart Track` 428; `2111-Highways` 47; `21120-Primary Road` 37; `2130-Airfield runways` 5; `21510-Harbours` 2
- `dmg_src_name`: `Pleiades-1A-1B` 2,782
- `or_src_name`: `Pleiades-1A-1B` 2,535; `Open Street Map` 247

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-transportation/emsr799-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR799](../README.md).
- AOI outlines: `aoi_number` joins [emsr799-analysis-extent](../emsr799-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
