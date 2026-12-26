# emsr843-facilities: agent guide

EMSR843, Flood in Italy (Italy), activated 2025-09-22. AOIs: 02 Blevio.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR843_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Damaged` 2; `Destroyed` 1
- `obj_type`: `24-Other Civil Engineering Works` 3
- `info`: `2411-Sports grounds` 2; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `GeoEye-1` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-facilities/emsr843-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR843](../README.md).
- AOI outlines: `aoi_number` joins [emsr843-analysis-extent](../emsr843-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
