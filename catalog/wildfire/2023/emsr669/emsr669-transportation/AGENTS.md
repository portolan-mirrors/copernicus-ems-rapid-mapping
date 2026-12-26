# emsr669-transportation: agent guide

EMSR669, Wildfire in Germany (Germany), activated 2023-06-12. AOIs: 01 Vielank.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR669_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 19
- `product_type`: `GRA` 19
- `notation`: `Not Applicable` 19
- `det_method`: `Photo-interpretation` 19
- `damage_gra`: `Possibly damaged` 19
- `obj_type`: `211-Highways, Streets and Roads` 19
- `info`: `21124-Cart Track` 15; `21122-Local Road` 4
- `dmg_src_name`: `Pleiades-1A-1B` 19
- `or_src_name`: `Open Street Map` 19

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr669/emsr669-transportation/emsr669-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR669](../README.md).
- AOI outlines: `aoi_number` joins [emsr669-analysis-extent](../emsr669-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
