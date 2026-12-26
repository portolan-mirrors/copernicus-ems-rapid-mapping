# emsr933-transportation: agent guide

EMSR933, Flood in Crete, Greece (Greece), activated 2026-10-04. AOIs: 03 Tzermiado.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR933_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,801
- `product_type`: `GRA` 1,801
- `notation`: `Not Applicable` 1,801
- `det_method`: `Photo-interpretation` 1,801
- `damage_gra`: `No visible damage` 1,633; `Possibly damaged` 168
- `obj_type`: `211-Highways, Streets and Roads` 1,801
- `info`: `21124-Cart Track` 1,071; `21122-Local Road` 687; `21121-Secondary Road` 43
- `dmg_src_name`: `Legion` 1,801
- `or_src_name`: `Open Street Map` 1,801

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-transportation/emsr933-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR933](../README.md).
- AOI outlines: `aoi_number` joins [emsr933-analysis-extent](../emsr933-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
