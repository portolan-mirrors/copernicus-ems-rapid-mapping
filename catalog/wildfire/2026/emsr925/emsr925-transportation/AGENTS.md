# emsr925-transportation: agent guide

EMSR925, Wildfire in Segorbe, Spain (Spain), activated 2026-08-21. AOIs: 01 Gátova.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR925_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 769
- `product_type`: `GRA` 769
- `notation`: `Not Applicable` 769
- `det_method`: `Not Applicable` 769
- `damage_gra`: `No visible damage` 653; `Not Analysed` 116
- `obj_type`: `211-Highways, Streets and Roads` 768; `212-Railways` 1
- `info`: `21124-Cart Track` 607; `21122-Local Road` 126; `21120-Primary Road` 19; `2111-Highways` 16; `2121-Long-distance railways` 1
- `dmg_src_name`: `SPOT-6-7` 769
- `or_src_name`: `Open Street Map` 769

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-transportation/emsr925-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR925](../README.md).
- AOI outlines: `aoi_number` joins [emsr925-analysis-extent](../emsr925-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
