# emsr663-transportation: agent guide

EMSR663, Flood in Mozambique (Mozambique), activated 2023-05-15. AOIs: 01 Burnett.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR663_AOI01_GRA_PRODUCT_v4.zip`.

Rows by value:

- `source_layer`: `transportationL` 193
- `product_type`: `GRA` 193
- `notation`: `Not Applicable` 193
- `det_method`: `Photo-interpretation` 193
- `damage_gra`: `Damaged` 146; `Possibly damaged` 39; `Destroyed` 8
- `obj_type`: `211-Highways, Streets and Roads` 193
- `info`: `21122-Local Road` 175; `21124-Cart Track` 18
- `dmg_src_name`: `Pleiades-1A-1B` 193
- `or_src_name`: `Open Street Map` 183; `Pleiades-1A-1B` 10

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-transportation/emsr663-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR663](../README.md).
- AOI outlines: `aoi_number` joins [emsr663-analysis-extent](../emsr663-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
