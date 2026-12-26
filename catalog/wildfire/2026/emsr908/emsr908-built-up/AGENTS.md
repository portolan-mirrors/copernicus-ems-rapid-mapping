# emsr908-built-up: agent guide

EMSR908, Wildfires in Castilla y Leon, Spain and Norte, Portugal (Spain, Portugal), activated 2026-07-30. AOIs: 01 Fermoselle.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR908_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 169
- `product_type`: `GRA` 169
- `notation`: `Building point` 169
- `det_method`: `Photo-interpretation` 169
- `damage_gra`: `Possibly damaged` 80; `Damaged` 76; `Destroyed` 13
- `obj_type`: `995-Unclassified` 169
- `info`: `997-Not Applicable` 169
- `dmg_src_name`: `SPOT-6-7` 169
- `or_src_name`: `Overture` 158; `Open Street Map` 11

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-built-up/emsr908-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR908](../README.md).
- AOI outlines: `aoi_number` joins [emsr908-analysis-extent](../emsr908-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR908' selects these rows.
