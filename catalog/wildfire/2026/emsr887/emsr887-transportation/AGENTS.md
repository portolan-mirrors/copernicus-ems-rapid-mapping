# emsr887-transportation: agent guide

EMSR887, Wildfire in Congosto, Spain (Spain), activated 2026-07-03. AOIs: 01 Congosto.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR887_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 25
- `product_type`: `GRA` 25
- `notation`: `Not Applicable` 25
- `det_method`: `Photo-interpretation` 25
- `damage_gra`: `No visible damage` 25
- `obj_type`: `211-Highways, Streets and Roads` 25
- `info`: `21124-Cart Track` 25
- `dmg_src_name`: `Legion` 25
- `or_src_name`: `Open Street Map` 25

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr887/emsr887-transportation/emsr887-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR887](../README.md).
- AOI outlines: `aoi_number` joins [emsr887-analysis-extent](../emsr887-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
