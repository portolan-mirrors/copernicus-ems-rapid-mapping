# emsr691-transportation: agent guide

EMSR691, Landslide in western Slovenia (Slovenia), activated 2023-08-31. AOIs: 01 Pasja Ravan.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR691_AOI01_GRA_MONIT01_v1.zip`, `EMSR691_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 36
- `product_type`: `GRA` 36
- `notation`: `Not Applicable` 36
- `det_method`: `Photo-interpretation` 36
- `damage_gra`: `Damaged` 24; `Possibly damaged` 8; `Destroyed` 4
- `obj_type`: `211-Highways, Streets and Roads` 36
- `info`: `21124-Cart Track` 31; `21122-Local Road` 5
- `dmg_src_name`: `Drone Imagery` 22; `Pleiades-1A-1B` 14
- `or_src_name`: `Open Street Map` 36

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr691/emsr691-transportation/emsr691-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR691](../README.md).
- AOI outlines: `aoi_number` joins [emsr691-analysis-extent](../emsr691-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
