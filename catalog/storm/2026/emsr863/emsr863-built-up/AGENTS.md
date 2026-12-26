# emsr863-built-up: agent guide

EMSR863, Tropical Cyclone FYTIA in  Madagascar (Madagascar), activated 2026-02-02. AOIs: 20 Ambato Boeny.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR863_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 67
- `product_type`: `GRA` 67
- `notation`: `Building point` 67
- `det_method`: `Photo-interpretation` 67
- `damage_gra`: `Possibly damaged` 58; `Damaged` 8; `Destroyed` 1
- `obj_type`: `11-Residential Buildings` 66; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 66; `127-Other non-residential buildings` 1
- `dmg_src_name`: `Legion` 67
- `or_src_name`: `ESRI World Imagery` 60; `Open Street Map` 6; `Legion` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-built-up/emsr863-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR863](../README.md).
- AOI outlines: `aoi_number` joins [emsr863-analysis-extent](../emsr863-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR863' selects these rows.
