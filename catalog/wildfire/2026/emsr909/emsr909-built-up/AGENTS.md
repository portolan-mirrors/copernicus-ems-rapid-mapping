# emsr909-built-up: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,092
- `product_type`: `GRA` 1,092
- `notation`: `Building point` 1,092
- `det_method`: `Photo-interpretation` 1,092
- `damage_gra`: `Possibly damaged` 1,047; `Damaged` 45
- `obj_type`: `11-Residential Buildings` 1,092
- `info`: `997-Not Applicable` 1,092
- `dmg_src_name`: `SPOT-6-7` 1,092
- `or_src_name`: `Overture` 1,092

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-built-up/emsr909-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- AOI outlines: `aoi_number` joins [emsr909-analysis-extent](../emsr909-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR909' selects these rows.
