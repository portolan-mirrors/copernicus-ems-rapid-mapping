# emsr887-built-up: agent guide

EMSR887, Wildfire in Congosto, Spain (Spain), activated 2026-07-03. AOIs: 01 Congosto.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR887_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1
- `product_type`: `GRA` 1
- `notation`: `Building point` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `12-Non-residential Buildings` 1
- `info`: `127-Other non-residential buildings` 1
- `dmg_src_name`: `Legion` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr887/emsr887-built-up/emsr887-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR887](../README.md).
- AOI outlines: `aoi_number` joins [emsr887-analysis-extent](../emsr887-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR887' selects these rows.
