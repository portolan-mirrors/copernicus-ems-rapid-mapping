# emsr719-built-up: agent guide

EMSR719, Wildfire in Tàrbena, Alicante, Spain (Spain), activated 2024-04-16. AOIs: 01 Tàrbena.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR719_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 30
- `product_type`: `GRA` 30
- `notation`: `Building point` 30
- `det_method`: `Not Applicable` 21; `Photo-interpretation` 9
- `damage_gra`: `Damaged` 22; `Possibly damaged` 7; `Destroyed` 1
- `obj_type`: `995-Unclassified` 21; `12-Non-residential Buildings` 9
- `info`: `997-Not Applicable` 30
- `dmg_src_name`: `Pleiades-1A-1B` 30
- `or_src_name`: `Open Street Map` 21; `WorldView-2` 9

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr719/emsr719-built-up/emsr719-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR719](../README.md).
- AOI outlines: `aoi_number` joins [emsr719-analysis-extent](../emsr719-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR719' selects these rows.
