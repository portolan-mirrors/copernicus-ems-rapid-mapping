# emsr795-transportation: agent guide

EMSR795, Flood in Italy (Italy), activated 2025-03-14. AOIs: 02 Sesto Fiorentino.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR795_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 6,644
- `product_type`: `GRA` 6,644
- `notation`: `Not Applicable` 6,644
- `det_method`: `Photo-interpretation` 6,644
- `damage_gra`: `No visible damage` 6,626; `Possibly damaged` 12; `Damaged` 5; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 6,403; `212-Railways` 241
- `info`: `21122-Local Road` 3,560; `21124-Cart Track` 1,620; `21121-Secondary Road` 525; `21120-Primary Road` 450; `2111-Highways` 248; `2121-Long-distance railways` 241
- `dmg_src_name`: `Pleiades-1A-1B` 6,644
- `or_src_name`: `Open Street Map` 6,644

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-transportation/emsr795-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR795](../README.md).
- AOI outlines: `aoi_number` joins [emsr795-analysis-extent](../emsr795-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
