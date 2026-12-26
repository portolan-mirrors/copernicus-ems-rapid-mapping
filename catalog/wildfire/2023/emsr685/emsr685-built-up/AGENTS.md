# emsr685-built-up: agent guide

EMSR685, Fire in Tenerife, Spain (Spain), activated 2023-08-16. AOIs: 01 Candelaria.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR685_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 207
- `product_type`: `GRA` 207
- `notation`: `Building point` 207
- `det_method`: `Photo-interpretation` 207
- `damage_gra`: `Possibly damaged` 161; `Damaged` 46
- `obj_type`: `995-Unclassified` 122; `12-Non-residential Buildings` 44; `11-Residential Buildings` 41
- `info`: `997-Not Applicable` 163; `1271-Non-residential farm buildings` 36; `127-Other non-residential buildings` 5; `1251-Industrial buildings` 3
- `dmg_src_name`: `GeoEye-1` 199; `WorldView-3` 8
- `or_src_name`: `Open Street Map` 207

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-built-up/emsr685-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR685](../README.md).
- AOI outlines: `aoi_number` joins [emsr685-analysis-extent](../emsr685-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR685' selects these rows.
