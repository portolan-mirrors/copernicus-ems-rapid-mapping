# emsr925-built-up: agent guide

EMSR925, Wildfire in Segorbe, Spain (Spain), activated 2026-08-21. AOIs: 01 Gátova.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR925_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 11
- `product_type`: `GRA` 11
- `notation`: `Building point` 11
- `det_method`: `Not Applicable` 11
- `damage_gra`: `Possibly damaged` 11
- `obj_type`: `995-Unclassified` 11
- `info`: `997-Not Applicable` 11
- `dmg_src_name`: `SPOT-6-7` 11
- `or_src_name`: `Open Street Map` 11

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-built-up/emsr925-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR925](../README.md).
- AOI outlines: `aoi_number` joins [emsr925-analysis-extent](../emsr925-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR925' selects these rows.
