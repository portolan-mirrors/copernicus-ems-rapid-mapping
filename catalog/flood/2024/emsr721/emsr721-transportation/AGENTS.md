# emsr721-transportation: agent guide

EMSR721, Flood in Lombardy, Italy (Italy), activated 2024-05-16. AOIs: 01 Gorgonzola.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR721_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 134
- `product_type`: `GRA` 134
- `notation`: `Not Applicable` 134
- `det_method`: `Photo-interpretation` 134
- `damage_gra`: `Possibly damaged` 134
- `obj_type`: `211-Highways, Streets and Roads` 134
- `info`: `21122-Local Road` 60; `21124-Cart Track` 44; `21123-No Driveway` 21; `21120-Primary Road` 7; `21121-Secondary Road` 2
- `dmg_src_name`: `Pleiades-1A-1B` 110; `GeoEye-1` 24
- `or_src_name`: `Open Street Map` 134

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr721/emsr721-transportation/emsr721-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR721](../README.md).
- AOI outlines: `aoi_number` joins [emsr721-analysis-extent](../emsr721-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
