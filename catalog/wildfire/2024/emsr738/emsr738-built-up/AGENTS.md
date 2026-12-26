# emsr738-built-up: agent guide

EMSR738, Wildfire in Bulgaria (Bulgaria), activated 2024-07-18. AOIs: 01 Gorska Polyana.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR738_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 164
- `product_type`: `GRA` 164
- `notation`: `Building point` 164
- `det_method`: `Photo-interpretation` 164
- `damage_gra`: `Possibly damaged` 164
- `obj_type`: `11-Residential Buildings` 153; `995-Unclassified` 11
- `info`: `997-Not Applicable` 164
- `dmg_src_name`: `WorldView-3` 164
- `or_src_name`: `SPOT-6-7` 153; `Open Street Map` 11

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-built-up/emsr738-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR738](../README.md).
- AOI outlines: `aoi_number` joins [emsr738-analysis-extent](../emsr738-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR738' selects these rows.
