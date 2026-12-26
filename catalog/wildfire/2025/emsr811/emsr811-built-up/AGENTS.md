# emsr811-built-up: agent guide

EMSR811, Wildfire in Latakia, Syria (Syria), activated 2025-07-07. AOIs: 01 Turkmen Mountain.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR811_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 904
- `product_type`: `GRA` 904
- `notation`: `Building point` 904
- `det_method`: `Photo-interpretation` 904
- `damage_gra`: `Possibly damaged` 892; `Destroyed` 8; `Damaged` 4
- `obj_type`: `11-Residential Buildings` 836; `12-Non-residential Buildings` 68
- `info`: `997-Not Applicable` 836; `127-Other non-residential buildings` 68
- `dmg_src_name`: `GeoEye-1` 904
- `or_src_name`: `Open Street Map` 810; `WorldView-2` 92; `Pleiades Neo` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-built-up/emsr811-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR811](../README.md).
- AOI outlines: `aoi_number` joins [emsr811-analysis-extent](../emsr811-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR811' selects these rows.
