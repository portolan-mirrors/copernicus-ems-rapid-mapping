# emsr799-built-up: agent guide

EMSR799, Flood in Bolivia (Bolivia), activated 2025-04-11. AOIs: 03 Rio Mamore.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR799_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 333
- `product_type`: `GRA` 333
- `notation`: `Building point` 333
- `det_method`: `Photo-interpretation` 333
- `damage_gra`: `Damaged` 278; `Possibly damaged` 49; `Destroyed` 6
- `obj_type`: `11-Residential Buildings` 333
- `info`: `997-Not Applicable` 333
- `dmg_src_name`: `Pleiades-1A-1B` 333
- `or_src_name`: `Pleiades-1A-1B` 257; `WorldView-3` 51; `Open Street Map` 25

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-built-up/emsr799-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR799](../README.md).
- AOI outlines: `aoi_number` joins [emsr799-analysis-extent](../emsr799-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR799' selects these rows.
