# emsr812-transportation: agent guide

EMSR812, Wildfire in Pauls, Spain (Spain), activated 2025-07-08. AOIs: 01 Pauls.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR812_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,676
- `product_type`: `GRA` 2,676
- `notation`: `Not Applicable` 2,676
- `det_method`: `Photo-interpretation` 2,676
- `damage_gra`: `No visible damage` 2,660; `Possibly damaged` 12; `Damaged` 4
- `obj_type`: `211-Highways, Streets and Roads` 2,675; `212-Railways` 1
- `info`: `21124-Cart Track` 1,452; `21122-Local Road` 1,013; `21120-Primary Road` 181; `21121-Secondary Road` 29; `2121-Long-distance railways` 1
- `dmg_src_name`: `Pleiades-1A-1B` 2,676
- `or_src_name`: `Open Street Map` 2,676

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr812/emsr812-transportation/emsr812-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR812](../README.md).
- AOI outlines: `aoi_number` joins [emsr812-analysis-extent](../emsr812-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
