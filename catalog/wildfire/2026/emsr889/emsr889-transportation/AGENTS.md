# emsr889-transportation: agent guide

EMSR889, Wildfire in Pyrenees Regional Park, France (France), activated 2026-07-07. AOIs: 01 Trevillach.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR889_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,905
- `product_type`: `GRA` 4,905
- `notation`: `Not Applicable` 4,905
- `det_method`: `Photo-interpretation` 4,905
- `damage_gra`: `No visible damage` 4,905
- `obj_type`: `211-Highways, Streets and Roads` 4,877; `212-Railways` 27; `213-Airfield` 1
- `info`: `21124-Cart Track` 2,506; `21122-Local Road` 1,987; `21120-Primary Road` 235; `21121-Secondary Road` 136; `2121-Long-distance railways` 27; `2111-Highways` 13; `2130-Airfield runways` 1
- `dmg_src_name`: `Legion` 4,905
- `or_src_name`: `Open Street Map` 4,905

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-transportation/emsr889-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR889](../README.md).
- AOI outlines: `aoi_number` joins [emsr889-analysis-extent](../emsr889-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
