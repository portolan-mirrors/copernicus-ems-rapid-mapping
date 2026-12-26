# emsr910-built-up: agent guide

EMSR910, Wildfire in Achaia, Greece (Greece), activated 2026-08-01. AOIs: 01 Kamares.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR910_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 105
- `product_type`: `GRA` 105
- `notation`: `Building point` 105
- `det_method`: `Photo-interpretation` 105
- `damage_gra`: `Possibly damaged` 105
- `obj_type`: `995-Unclassified` 105
- `info`: `997-Not Applicable` 105
- `dmg_src_name`: `Legion` 105
- `or_src_name`: `Overture` 105

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr910/emsr910-built-up/emsr910-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR910](../README.md).
- AOI outlines: `aoi_number` joins [emsr910-analysis-extent](../emsr910-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR910' selects these rows.
