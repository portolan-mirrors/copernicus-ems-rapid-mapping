# emsr905-transportation: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,310
- `product_type`: `GRA` 5,310
- `notation`: `Not Applicable` 5,310
- `det_method`: `Photo-interpretation` 5,310
- `damage_gra`: `No visible damage` 5,310
- `obj_type`: `211-Highways, Streets and Roads` 5,310
- `info`: `21122-Local Road` 2,850; `21124-Cart Track` 1,868; `21121-Secondary Road` 390; `2111-Highways` 149; `21120-Primary Road` 53
- `dmg_src_name`: `Not Applicable` 5,310
- `or_src_name`: `Open Street Map` 5,310

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-transportation/emsr905-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- AOI outlines: `aoi_number` joins [emsr905-analysis-extent](../emsr905-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
