# emsr795-built-up: agent guide

EMSR795, Flood in Italy (Italy), activated 2025-03-14. AOIs: 02 Sesto Fiorentino.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR795_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 56
- `product_type`: `GRA` 56
- `notation`: `Building point` 56
- `det_method`: `Photo-interpretation` 56
- `damage_gra`: `Possibly damaged` 46; `Damaged` 10
- `obj_type`: `11-Residential Buildings` 54; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 54; `1222-Police station` 1; `1251-Industrial buildings` 1
- `dmg_src_name`: `Pleiades-1A-1B` 56
- `or_src_name`: `Open Street Map` 56

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-built-up/emsr795-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR795](../README.md).
- AOI outlines: `aoi_number` joins [emsr795-analysis-extent](../emsr795-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR795' selects these rows.
