# emsr888-transportation: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,810
- `product_type`: `GRA` 1,810
- `notation`: `Not Applicable` 1,810
- `det_method`: `Photo-interpretation` 1,810
- `damage_gra`: `No visible damage` 1,810
- `obj_type`: `211-Highways, Streets and Roads` 1,810
- `info`: `21122-Local Road` 1,022; `21124-Cart Track` 704; `2111-Highways` 45; `21120-Primary Road` 25; `21121-Secondary Road` 14
- `dmg_src_name`: `Legion` 1,810
- `or_src_name`: `Open Street Map` 1,810

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-transportation/emsr888-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- AOI outlines: `aoi_number` joins [emsr888-analysis-extent](../emsr888-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
