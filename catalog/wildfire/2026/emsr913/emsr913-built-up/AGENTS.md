# emsr913-built-up: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 59
- `product_type`: `GRA` 59
- `notation`: `Building point` 59
- `det_method`: `Photo-interpretation` 59
- `damage_gra`: `Possibly damaged` 59
- `obj_type`: `11-Residential Buildings` 29; `12-Non-residential Buildings` 29; `995-Unclassified` 1
- `info`: `997-Not Applicable` 30; `1271-Non-residential farm buildings` 29
- `dmg_src_name`: `WorldView-3` 59
- `or_src_name`: `WorldView-3` 56; `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-built-up/emsr913-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- AOI outlines: `aoi_number` joins [emsr913-analysis-extent](../emsr913-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR913' selects these rows.
