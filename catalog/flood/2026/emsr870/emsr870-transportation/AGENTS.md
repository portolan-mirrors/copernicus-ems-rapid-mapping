# emsr870-transportation: agent guide

EMSR870, Flood in Ecuador (Ecuador), activated 2026-03-11. AOIs: 13 Babahoyo.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR870_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,086
- `product_type`: `GRA` 1,086
- `notation`: `Not Applicable` 1,086
- `det_method`: `Photo-interpretation` 1,086
- `damage_gra`: `No visible damage` 1,027; `Damaged` 35; `Possibly damaged` 24
- `obj_type`: `211-Highways, Streets and Roads` 1,086
- `info`: `21122-Local Road` 842; `21120-Primary Road` 193; `21124-Cart Track` 28; `2111-Highways` 22; `21121-Secondary Road` 1
- `dmg_src_name`: `Legion` 1,086
- `or_src_name`: `Open Street Map` 1,086

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-transportation/emsr870-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR870](../README.md).
- AOI outlines: `aoi_number` joins [emsr870-analysis-extent](../emsr870-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
