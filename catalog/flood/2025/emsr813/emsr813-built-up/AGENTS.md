# emsr813-built-up: agent guide

EMSR813, Flood in Ecuador (Ecuador), activated 2025-07-08. AOIs: 01 Cumbaratza.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR813_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2
- `product_type`: `GRA` 2
- `notation`: `Building point` 2
- `det_method`: `Photo-interpretation` 2
- `damage_gra`: `Destroyed` 2
- `obj_type`: `11-Residential Buildings` 2
- `info`: `997-Not Applicable` 2
- `dmg_src_name`: `Pleiades-1A-1B` 2
- `or_src_name`: `WorldView-3` 2

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr813/emsr813-built-up/emsr813-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR813](../README.md).
- AOI outlines: `aoi_number` joins [emsr813-analysis-extent](../emsr813-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR813' selects these rows.
