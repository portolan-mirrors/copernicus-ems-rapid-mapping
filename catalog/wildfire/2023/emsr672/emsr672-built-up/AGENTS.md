# emsr672-built-up: agent guide

EMSR672, Wildfire in Attica, Greece (Greece), activated 2023-07-17. AOIs: 01 Kouvaras.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR672_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `builtUpA` 299
- `product_type`: `GRA` 299
- `notation`: `Building block` 299
- `det_method`: `Photo-interpretation` 299
- `damage_gra`: `Possibly damaged` 299
- `obj_type`: `11-Residential Buildings` 294; `12-Non-residential Buildings` 5
- `info`: `997-Not Applicable` 294; `1251-Industrial buildings` 4; `125-Industrial buildings and warehouses` 1
- `dmg_src_name`: `Pleiades-1A-1B` 299
- `or_src_name`: `ESRI World Imagery` 273; `Open Street Map` 26

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr672/emsr672-built-up/emsr672-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR672](../README.md).
- AOI outlines: `aoi_number` joins [emsr672-analysis-extent](../emsr672-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR672' selects these rows.
