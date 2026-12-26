# emsr682-transportation: agent guide

EMSR682, Wildfire in Portbou, Spain (Spain), activated 2023-08-05. AOIs: 01 Portbou.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR682_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 41
- `product_type`: `GRA` 41
- `notation`: `Not Applicable` 41
- `det_method`: `Photo-interpretation` 41
- `damage_gra`: `Possibly damaged` 41
- `obj_type`: `211-Highways, Streets and Roads` 35; `212-Railways` 6
- `info`: `21124-Cart Track` 35; `2121-Long-distance railways` 6
- `dmg_src_name`: `Pleiades-1A-1B` 41
- `or_src_name`: `Open Street Map` 41

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-transportation/emsr682-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR682](../README.md).
- AOI outlines: `aoi_number` joins [emsr682-analysis-extent](../emsr682-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
