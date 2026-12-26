# emsr826-built-up: agent guide

EMSR826, Wildfire in Spain (Spain), activated 2025-08-08. AOIs: 01 El Arenal.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR826_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 34
- `product_type`: `GRA` 34
- `notation`: `Building point` 34
- `det_method`: `Photo-interpretation` 34
- `damage_gra`: `Possibly damaged` 26; `Destroyed` 5; `Damaged` 3
- `obj_type`: `11-Residential Buildings` 33; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 33; `127-Other non-residential buildings` 1
- `dmg_src_name`: `Pleiades-1A-1B` 34
- `or_src_name`: `GeoEye-1` 33; `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr826/emsr826-built-up/emsr826-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR826](../README.md).
- AOI outlines: `aoi_number` joins [emsr826-analysis-extent](../emsr826-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR826' selects these rows.
