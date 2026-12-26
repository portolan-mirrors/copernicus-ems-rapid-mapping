# emsr896-built-up: agent guide

EMSR896, Wildfire in Aragon, Spain (Spain), activated 2026-07-16. AOIs: 01 Asin.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR896_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 357
- `product_type`: `GRA` 357
- `notation`: `Building point` 357
- `det_method`: `Photo-interpretation` 357
- `damage_gra`: `Possibly damaged` 357
- `obj_type`: `11-Residential Buildings` 284; `12-Non-residential Buildings` 73
- `info`: `997-Not Applicable` 284; `127-Other non-residential buildings` 73
- `dmg_src_name`: `SPOT-6-7` 357
- `or_src_name`: `Overture` 357

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-built-up/emsr896-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR896](../README.md).
- AOI outlines: `aoi_number` joins [emsr896-analysis-extent](../emsr896-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR896' selects these rows.
