# emsr898-built-up: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 186
- `product_type`: `GRA` 186
- `notation`: `Building point` 186
- `det_method`: `Photo-interpretation` 180; `Not Applicable` 6
- `damage_gra`: `Possibly damaged` 155; `Damaged` 31
- `obj_type`: `995-Unclassified` 143; `11-Residential Buildings` 37; `12-Non-residential Buildings` 6
- `info`: `997-Not Applicable` 180; `127-Other non-residential buildings` 6
- `dmg_src_name`: `Legion` 186
- `or_src_name`: `Open Street Map` 105; `Overture` 45; `ESRI World Imagery` 36

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-built-up/emsr898-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- AOI outlines: `aoi_number` joins [emsr898-analysis-extent](../emsr898-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR898' selects these rows.
