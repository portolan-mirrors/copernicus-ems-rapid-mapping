# emsr893-transportation: agent guide

EMSR893, Wildfire in Island of Korcula, Croatia (Croatia), activated 2026-07-11. AOIs: 01 Korcula.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR893_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 839
- `product_type`: `GRA` 839
- `notation`: `Not Applicable` 839
- `det_method`: `Photo-interpretation` 839
- `damage_gra`: `No visible damage` 839
- `obj_type`: `211-Highways, Streets and Roads` 839
- `info`: `21124-Cart Track` 419; `21122-Local Road` 352; `21121-Secondary Road` 50; `21120-Primary Road` 18
- `dmg_src_name`: `Legion` 839
- `or_src_name`: `Open Street Map` 839

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr893/emsr893-transportation/emsr893-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR893](../README.md).
- AOI outlines: `aoi_number` joins [emsr893-analysis-extent](../emsr893-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
