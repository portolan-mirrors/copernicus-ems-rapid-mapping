# emsr715-built-up: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso, 02 Santa Cruz.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_GRA_PRODUCT_v3.zip`, `EMSR715_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 413
- `product_type`: `GRA` 413
- `notation`: `Building block` 409; `Built up area` 4
- `det_method`: `Photo-interpretation` 413
- `damage_gra`: `Possibly damaged` 230; `Damaged` 182; `Destroyed` 1
- `obj_type`: `11-Residential Buildings` 380; `12-Non-residential Buildings` 33
- `info`: `997-Not Applicable` 380; `1251-Industrial buildings` 22; `1263-School, university and research buildings` 8; `127-Other non-residential buildings` 3
- `dmg_src_name`: `WorldView-2` 409; `Sentinel-2` 4
- `or_src_name`: `Open Street Map` 326; `Sentinel-2` 87

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-built-up/emsr715-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- AOI outlines: `aoi_number` joins [emsr715-analysis-extent](../emsr715-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR715' selects these rows.
