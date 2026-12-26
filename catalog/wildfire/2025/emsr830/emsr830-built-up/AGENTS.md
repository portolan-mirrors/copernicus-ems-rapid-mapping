# emsr830-built-up: agent guide

EMSR830, Wildfire in Campania, Italy (Italy), activated 2025-08-09. AOIs: 01 Terzigno.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR830_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 24
- `product_type`: `GRA` 24
- `notation`: `Building point` 24
- `det_method`: `Photo-interpretation` 24
- `damage_gra`: `Damaged` 14; `Possibly damaged` 9; `Destroyed` 1
- `obj_type`: `995-Unclassified` 13; `11-Residential Buildings` 9; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 22; `1271-Non-residential farm buildings` 2
- `dmg_src_name`: `WorldView-3` 24
- `or_src_name`: `Open Street Map` 24

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-built-up/emsr830-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR830](../README.md).
- AOI outlines: `aoi_number` joins [emsr830-analysis-extent](../emsr830-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR830' selects these rows.
