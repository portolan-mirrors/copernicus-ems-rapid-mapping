# emsr817-built-up: agent guide

EMSR817, Wildfires in Castilla y Leon Spain (Spain), activated 2025-07-24. AOIs: 01 Navaluenga.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR817_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 133
- `product_type`: `GRA` 133
- `notation`: `Building point` 133
- `det_method`: `Not Applicable` 133
- `damage_gra`: `Possibly damaged` 101; `Damaged` 26; `Destroyed` 6
- `obj_type`: `995-Unclassified` 61; `11-Residential Buildings` 43; `12-Non-residential Buildings` 29
- `info`: `997-Not Applicable` 104; `127-Other non-residential buildings` 29
- `dmg_src_name`: `Pleiades-1A-1B` 133
- `or_src_name`: `PlanetScope` 131; `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr817/emsr817-built-up/emsr817-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR817](../README.md).
- AOI outlines: `aoi_number` joins [emsr817-analysis-extent](../emsr817-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR817' selects these rows.
