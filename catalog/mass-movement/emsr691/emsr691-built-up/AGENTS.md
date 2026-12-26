# emsr691-built-up: agent guide

EMSR691, Landslide in western Slovenia (Slovenia), activated 2023-08-31. AOIs: 01 Pasja Ravan.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR691_AOI01_GRA_MONIT01_v1.zip`, `EMSR691_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 12
- `product_type`: `GRA` 12
- `notation`: `Building point` 12
- `det_method`: `Photo-interpretation` 12
- `damage_gra`: `Damaged` 6; `Destroyed` 3; `Possibly damaged` 3
- `obj_type`: `11-Residential Buildings` 12
- `info`: `997-Not Applicable` 12
- `dmg_src_name`: `Drone Imagery` 7; `Pleiades-1A-1B` 5
- `or_src_name`: `Open Street Map` 10; `WorldView-3` 2

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr691/emsr691-built-up/emsr691-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR691](../README.md).
- AOI outlines: `aoi_number` joins [emsr691-analysis-extent](../emsr691-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR691' selects these rows.
