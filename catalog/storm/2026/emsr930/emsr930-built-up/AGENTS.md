# emsr930-built-up: agent guide

EMSR930, Storm in Basilicata, Italy. (Italy), activated 2026-09-07. AOIs: 01 Policoro, 02 Scanzano Jonico.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR930_AOI01_GRA_MONIT01_v1.zip`, `EMSR930_AOI01_GRA_PRODUCT_v1.zip`, `EMSR930_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 404
- `product_type`: `GRA` 404
- `notation`: `Building point` 404
- `det_method`: `Photo-interpretation` 404
- `damage_gra`: `Damaged` 352; `Possibly damaged` 37; `Destroyed` 15
- `obj_type`: `12-Non-residential Buildings` 404
- `info`: `1271-Non-residential farm buildings` 403; `1265-Sports halls` 1
- `dmg_src_name`: `WorldView-3` 229; `Legion` 175
- `or_src_name`: `Pleiades-1A-1B` 358; `Legion` 46

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-built-up/emsr930-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR930](../README.md).
- AOI outlines: `aoi_number` joins [emsr930-analysis-extent](../emsr930-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR930' selects these rows.
