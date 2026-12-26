# emsr671-built-up: agent guide

EMSR671, Wildfire in La Palma, Spain (Spain), activated 2023-07-15. AOIs: 01 Puntagorda.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR671_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpA` 169
- `product_type`: `GRA` 169
- `notation`: `Building block` 169
- `det_method`: `Photo-interpretation` 169
- `damage_gra`: `Damaged` 120; `Possibly damaged` 39; `Destroyed` 10
- `obj_type`: `11-Residential Buildings` 169
- `info`: `997-Not Applicable` 169
- `dmg_src_name`: `Pleiades-1A-1B` 169
- `or_src_name`: `Pleiades-1A-1B` 162; `Open Street Map` 7

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-built-up/emsr671-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR671](../README.md).
- AOI outlines: `aoi_number` joins [emsr671-analysis-extent](../emsr671-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR671' selects these rows.
