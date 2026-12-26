# emsr791-built-up: agent guide

EMSR791, Snowfall impact in Guria, Georgia (Georgia), activated 2025-02-27. AOIs: 04 Ozurgeti.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR791_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 17
- `product_type`: `GRA` 17
- `notation`: `Building point` 17
- `det_method`: `Photo-interpretation` 17
- `damage_gra`: `Possibly damaged` 9; `Destroyed` 5; `Damaged` 3
- `obj_type`: `12-Non-residential Buildings` 17
- `info`: `127-Other non-residential buildings` 17
- `dmg_src_name`: `GeoEye-1` 17
- `or_src_name`: `Pleiades-1A-1B` 10; `Open Street Map` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-built-up/emsr791-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR791](../README.md).
- AOI outlines: `aoi_number` joins [emsr791-analysis-extent](../emsr791-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR791' selects these rows.
