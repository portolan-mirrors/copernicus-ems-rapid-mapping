# emsr873-transportation: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,562
- `product_type`: `GRA` 3,562
- `notation`: `Not Applicable` 3,562
- `det_method`: `Photo-interpretation` 3,562
- `damage_gra`: `No visible damage` 3,562
- `obj_type`: `211-Highways, Streets and Roads` 3,543; `212-Railways` 19
- `info`: `21122-Local Road` 1,964; `21124-Cart Track` 1,385; `21121-Secondary Road` 130; `21120-Primary Road` 64; `2121-Long-distance railways` 19
- `dmg_src_name`: `SPOT-6-7` 3,562
- `or_src_name`: `Open Street Map` 3,562

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-transportation/emsr873-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- AOI outlines: `aoi_number` joins [emsr873-analysis-extent](../emsr873-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
