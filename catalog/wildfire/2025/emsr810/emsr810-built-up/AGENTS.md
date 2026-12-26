# emsr810-built-up: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5
- `product_type`: `GRA` 5
- `notation`: `Building point` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `12-Non-residential Buildings` 4; `995-Unclassified` 1
- `info`: `127-Other non-residential buildings` 2; `1279-Military` 2; `997-Not Applicable` 1
- `dmg_src_name`: `Pleiades-1A-1B` 5
- `or_src_name`: `Pleiades-1A-1B` 4; `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-built-up/emsr810-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- AOI outlines: `aoi_number` joins [emsr810-analysis-extent](../emsr810-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR810' selects these rows.
