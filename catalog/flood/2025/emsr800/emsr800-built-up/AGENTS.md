# emsr800-built-up: agent guide

EMSR800, Flood in Lombardy - Italy (Italy), activated 2025-04-18. AOIs: 01 San Sebastiano da Po.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR800_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5
- `product_type`: `GRA` 5
- `notation`: `Building point` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Damaged` 3; `Possibly damaged` 2
- `obj_type`: `12-Non-residential Buildings` 3; `11-Residential Buildings` 2
- `info`: `1271-Non-residential farm buildings` 3; `997-Not Applicable` 2
- `dmg_src_name`: `Pleiades-1A-1B` 5
- `or_src_name`: `WorldView-2` 5

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr800/emsr800-built-up/emsr800-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR800](../README.md).
- AOI outlines: `aoi_number` joins [emsr800-analysis-extent](../emsr800-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR800' selects these rows.
