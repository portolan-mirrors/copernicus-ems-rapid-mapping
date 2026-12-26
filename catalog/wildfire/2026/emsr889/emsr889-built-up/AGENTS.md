# emsr889-built-up: agent guide

EMSR889, Wildfire in Pyrenees Regional Park, France (France), activated 2026-07-07. AOIs: 01 Trevillach.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR889_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 124
- `product_type`: `GRA` 124
- `notation`: `Building point` 124
- `det_method`: `Photo-interpretation` 124
- `damage_gra`: `Possibly damaged` 124
- `obj_type`: `995-Unclassified` 98; `12-Non-residential Buildings` 23; `11-Residential Buildings` 3
- `info`: `997-Not Applicable` 101; `1274-Other buildings not elsewhere classified` 19; `1272-Buildings used as places of worship and for religious activities` 2; `1271-Non-residential farm buildings` 1; `1223-Fire station` 1
- `dmg_src_name`: `Legion` 124
- `or_src_name`: `Open Street Map` 124

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-built-up/emsr889-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR889](../README.md).
- AOI outlines: `aoi_number` joins [emsr889-analysis-extent](../emsr889-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR889' selects these rows.
