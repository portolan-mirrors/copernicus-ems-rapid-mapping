# emsr917-built-up: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 02 Kruje.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 22
- `product_type`: `GRA` 22
- `notation`: `Building point` 22
- `det_method`: `Photo-interpretation` 22
- `damage_gra`: `Possibly damaged` 18; `Damaged` 3; `Destroyed` 1
- `obj_type`: `11-Residential Buildings` 21; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 21; `127-Other non-residential buildings` 1
- `dmg_src_name`: `Legion` 22
- `or_src_name`: `Pleiades-1A-1B` 22

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-built-up/emsr917-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- AOI outlines: `aoi_number` joins [emsr917-analysis-extent](../emsr917-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR917' selects these rows.
