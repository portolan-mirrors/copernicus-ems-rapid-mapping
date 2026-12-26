# emsr808-built-up: agent guide

EMSR808, Storm in Gironde Coast, France (France), activated 2025-06-27. AOIs: 07 Gujan Mestras.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR808_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 3
- `product_type`: `GRA` 3
- `notation`: `Building point` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Destroyed` 2; `Damaged` 1
- `obj_type`: `11-Residential Buildings` 3
- `info`: `997-Not Applicable` 3
- `dmg_src_name`: `Pleiades Neo` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-built-up/emsr808-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR808](../README.md).
- AOI outlines: `aoi_number` joins [emsr808-analysis-extent](../emsr808-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR808' selects these rows.
