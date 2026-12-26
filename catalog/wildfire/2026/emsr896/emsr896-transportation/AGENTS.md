# emsr896-transportation: agent guide

EMSR896, Wildfire in Aragon, Spain (Spain), activated 2026-07-16. AOIs: 01 Asin.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR896_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 742
- `product_type`: `GRA` 742
- `notation`: `Not Applicable` 742
- `det_method`: `Photo-interpretation` 742
- `damage_gra`: `No visible damage` 742
- `obj_type`: `211-Highways, Streets and Roads` 742
- `info`: `21124-Cart Track` 462; `21122-Local Road` 269; `21121-Secondary Road` 11
- `dmg_src_name`: `SPOT-6-7` 742
- `or_src_name`: `Open Street Map` 742

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-transportation/emsr896-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR896](../README.md).
- AOI outlines: `aoi_number` joins [emsr896-analysis-extent](../emsr896-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
