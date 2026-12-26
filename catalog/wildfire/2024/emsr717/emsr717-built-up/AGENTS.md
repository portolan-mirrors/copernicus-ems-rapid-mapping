# emsr717-built-up: agent guide

EMSR717, Wildfires in Mexico (Mexico), activated 2024-04-06. AOIs: 01 Benito Juarez, 02 La Ciruela.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR717_AOI01_GRA_PRODUCT_v1.zip`, `EMSR717_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 10
- `product_type`: `GRA` 10
- `notation`: `Building point` 10
- `det_method`: `Not Applicable` 7; `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 10
- `obj_type`: `11-Residential Buildings` 9; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 9; `1251-Industrial buildings` 1
- `dmg_src_name`: `WorldView-2` 10
- `or_src_name`: `SPOT-6-7` 7; `Sentinel-2` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-built-up/emsr717-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR717](../README.md).
- AOI outlines: `aoi_number` joins [emsr717-analysis-extent](../emsr717-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR717' selects these rows.
