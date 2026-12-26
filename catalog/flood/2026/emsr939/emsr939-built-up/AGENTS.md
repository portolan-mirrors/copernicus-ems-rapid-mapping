# emsr939-built-up: agent guide

EMSR939, Flood in Manabi, Ecuador (Ecuador), activated 2026-12-07. AOIs: 01 San Vicente.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR939_AOI01_GRA_MONIT01_v1.zip`, `EMSR939_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 377
- `product_type`: `GRA` 377
- `notation`: `Building point` 377
- `det_method`: `Photo-interpretation` 377
- `damage_gra`: `Possibly damaged` 230; `Damaged` 99; `Destroyed` 48
- `obj_type`: `995-Unclassified` 254; `11-Residential Buildings` 96; `12-Non-residential Buildings` 27
- `info`: `997-Not Applicable` 350; `127-Other non-residential buildings` 27
- `dmg_src_name`: `Pleiades Neo` 220; `WorldView-3` 157
- `or_src_name`: `Open Street Map` 278; `Pleiades-1A-1B` 97; `Pleiades Neo` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-built-up/emsr939-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR939](../README.md).
- AOI outlines: `aoi_number` joins [emsr939-analysis-extent](../emsr939-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR939' selects these rows.
