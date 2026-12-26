# emsr875-transportation: agent guide

EMSR875, Wildfire in Bavaria, Germany (Germany), activated 2026-05-05. AOIs: 01 Sauruesselkopf.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR875_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 22
- `product_type`: `GRA` 22
- `notation`: `Not Applicable` 22
- `det_method`: `Not Applicable` 22
- `damage_gra`: `No visible damage` 22
- `obj_type`: `211-Highways, Streets and Roads` 22
- `info`: `21124-Cart Track` 22
- `dmg_src_name`: `Legion` 22
- `or_src_name`: `Open Street Map` 22

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-transportation/emsr875-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR875](../README.md).
- AOI outlines: `aoi_number` joins [emsr875-analysis-extent](../emsr875-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
