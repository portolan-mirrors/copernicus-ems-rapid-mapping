# emsr812-built-up: agent guide

EMSR812, Wildfire in Pauls, Spain (Spain), activated 2025-07-08. AOIs: 01 Pauls.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR812_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 36
- `product_type`: `GRA` 36
- `notation`: `Building point` 36
- `det_method`: `Photo-interpretation` 36
- `damage_gra`: `Possibly damaged` 31; `Damaged` 5
- `obj_type`: `11-Residential Buildings` 21; `12-Non-residential Buildings` 15
- `info`: `997-Not Applicable` 21; `1271-Non-residential farm buildings` 15
- `dmg_src_name`: `Pleiades-1A-1B` 36
- `or_src_name`: `Open Street Map` 36

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr812/emsr812-built-up/emsr812-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR812](../README.md).
- AOI outlines: `aoi_number` joins [emsr812-analysis-extent](../emsr812-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR812' selects these rows.
