# emsr742-transportation: agent guide

EMSR742, Storm in Latvia (Latvia), activated 2024-07-29. AOIs: 01 Jelgava.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR742_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 54
- `product_type`: `GRA` 54
- `notation`: `Not Applicable` 54
- `det_method`: `Photo-interpretation` 54
- `damage_gra`: `Possibly damaged` 49; `Damaged` 5
- `obj_type`: `211-Highways, Streets and Roads` 54
- `info`: `21122-Local Road` 38; `21124-Cart Track` 12; `21123-No Driveway` 4
- `dmg_src_name`: `GeoEye-1` 54
- `or_src_name`: `Open Street Map` 54

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-transportation/emsr742-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR742](../README.md).
- AOI outlines: `aoi_number` joins [emsr742-analysis-extent](../emsr742-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
