# emsr932-built-up: agent guide

EMSR932, Wildfire in Huelva Province, Spain (Spain), activated 2026-09-15. AOIs: 01 Santa Barbara de Casa.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR932_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 29
- `product_type`: `GRA` 29
- `notation`: `Building point` 29
- `det_method`: `Photo-interpretation` 29
- `damage_gra`: `Possibly damaged` 29
- `obj_type`: `995-Unclassified` 29
- `info`: `997-Not Applicable` 29
- `dmg_src_name`: `Legion` 29
- `or_src_name`: `Overture` 29

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr932/emsr932-built-up/emsr932-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR932](../README.md).
- AOI outlines: `aoi_number` joins [emsr932-analysis-extent](../emsr932-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR932' selects these rows.
