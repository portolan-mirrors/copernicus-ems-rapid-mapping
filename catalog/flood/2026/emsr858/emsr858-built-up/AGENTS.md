# emsr858-built-up: agent guide

EMSR858, Flood in  Southern Italy (Italy), activated 2026-01-19. AOIs: 12 Capo Comino.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR858_AOI12_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 9
- `product_type`: `GRA` 9
- `notation`: `Building point` 9
- `det_method`: `Photo-interpretation` 9
- `damage_gra`: `Possibly damaged` 6; `Damaged` 3
- `obj_type`: `12-Non-residential Buildings` 9
- `info`: `127-Other non-residential buildings` 9
- `dmg_src_name`: `WorldView-2` 9
- `or_src_name`: `Pleiades Neo` 9

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-built-up/emsr858-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR858](../README.md).
- AOI outlines: `aoi_number` joins [emsr858-analysis-extent](../emsr858-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR858' selects these rows.
