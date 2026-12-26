# emsr902-transportation: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,146; `transportationA` 1
- `product_type`: `GRA` 2,147
- `notation`: `Not Applicable` 2,147
- `det_method`: `Photo-interpretation` 2,147
- `damage_gra`: `No visible damage` 2,146; `Possibly damaged` 1
- `obj_type`: `211-Highways, Streets and Roads` 2,113; `213-Airfield` 33; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 1
- `info`: `21122-Local Road` 1,179; `21124-Cart Track` 741; `21121-Secondary Road` 189; `2130-Airfield runways` 33; `21120-Primary Road` 4; `21510-Harbours` 1
- `dmg_src_name`: `Legion` 2,147
- `or_src_name`: `Open Street Map` 2,147

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-transportation/emsr902-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- AOI outlines: `aoi_number` joins [emsr902-analysis-extent](../emsr902-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
