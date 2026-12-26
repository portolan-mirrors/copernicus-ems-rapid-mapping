# emsr920-transportation: agent guide

EMSR920, Wildfire in Huertgen Forest, Germany and Belgium (Germany, Belgium), activated 2026-08-14. AOIs: 01 Huertgen Forest, 03 Hautes - Fagnes.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR920_AOI01_GRA_PRODUCT_v1.zip`, `EMSR920_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,153
- `product_type`: `GRA` 4,153
- `notation`: `Not Applicable` 4,153
- `det_method`: `Photo-interpretation` 4,153
- `damage_gra`: `No visible damage` 4,153
- `obj_type`: `211-Highways, Streets and Roads` 4,141; `212-Railways` 11; `213-Airfield` 1
- `info`: `21124-Cart Track` 2,149; `21122-Local Road` 1,442; `21120-Primary Road` 396; `21121-Secondary Road` 154; `2121-Long-distance railways` 11; `2130-Airfield runways` 1
- `dmg_src_name`: `GeoSat-2` 2,965; `WorldView-3` 1,188
- `or_src_name`: `Open Street Map` 4,153

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-transportation/emsr920-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR920](../README.md).
- AOI outlines: `aoi_number` joins [emsr920-analysis-extent](../emsr920-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
