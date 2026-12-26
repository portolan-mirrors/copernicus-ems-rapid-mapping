# emsr892-built-up: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 209
- `product_type`: `GRA` 209
- `notation`: `Building point` 209
- `det_method`: `Photo-interpretation` 209
- `damage_gra`: `Possibly damaged` 183; `Damaged` 26
- `obj_type`: `12-Non-residential Buildings` 201; `11-Residential Buildings` 8
- `info`: `127-Other non-residential buildings` 201; `997-Not Applicable` 8
- `dmg_src_name`: `Legion` 209
- `or_src_name`: `ESRI World Imagery` 209

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-built-up/emsr892-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- AOI outlines: `aoi_number` joins [emsr892-analysis-extent](../emsr892-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR892' selects these rows.
