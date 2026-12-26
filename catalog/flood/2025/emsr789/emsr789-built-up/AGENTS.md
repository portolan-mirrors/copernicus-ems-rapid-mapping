# emsr789-built-up: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 06 Pinas.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 207
- `product_type`: `GRA` 207
- `notation`: `Building point` 207
- `det_method`: `Photo-interpretation` 207
- `damage_gra`: `Possibly damaged` 198; `Destroyed` 6; `Damaged` 3
- `obj_type`: `12-Non-residential Buildings` 133; `11-Residential Buildings` 74
- `info`: `127-Other non-residential buildings` 133; `997-Not Applicable` 74
- `dmg_src_name`: `Pleiades-1A-1B` 207
- `or_src_name`: `Pleiades-1A-1B` 206; `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-built-up/emsr789-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- AOI outlines: `aoi_number` joins [emsr789-analysis-extent](../emsr789-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR789' selects these rows.
