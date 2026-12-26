# emsr907-transportation: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,734
- `product_type`: `GRA` 5,734
- `notation`: `Not Applicable` 5,734
- `det_method`: `Photo-interpretation` 5,734
- `damage_gra`: `No visible damage` 5,734
- `obj_type`: `211-Highways, Streets and Roads` 5,724; `213-Airfield` 9; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 1
- `info`: `21124-Cart Track` 3,117; `21122-Local Road` 2,402; `21121-Secondary Road` 153; `21120-Primary Road` 52; `2130-Airfield runways` 9; `21510-Harbours` 1
- `dmg_src_name`: `WorldView-3` 5,734
- `or_src_name`: `Open Street Map` 5,734

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-transportation/emsr907-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- AOI outlines: `aoi_number` joins [emsr907-analysis-extent](../emsr907-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
