# emsr742-built-up: agent guide

EMSR742, Storm in Latvia (Latvia), activated 2024-07-29. AOIs: 01 Jelgava.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR742_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 61
- `product_type`: `GRA` 61
- `notation`: `Building point` 61
- `det_method`: `Photo-interpretation` 61
- `damage_gra`: `Damaged` 42; `Possibly damaged` 19
- `obj_type`: `995-Unclassified` 59; `12-Non-residential Buildings` 1; `11-Residential Buildings` 1
- `info`: `997-Not Applicable` 61
- `dmg_src_name`: `GeoEye-1` 61
- `or_src_name`: `Open Street Map` 61

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-built-up/emsr742-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR742](../README.md).
- AOI outlines: `aoi_number` joins [emsr742-analysis-extent](../emsr742-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR742' selects these rows.
