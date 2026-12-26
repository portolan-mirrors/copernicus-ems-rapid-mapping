# emsr807-built-up: agent guide

EMSR807, Wildfire in Greece (Greece), activated 2025-06-26. AOIs: 01 Thymari.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR807_AOI01_GRA_MONIT01_v2.zip`, `EMSR807_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 306
- `product_type`: `GRA` 306
- `notation`: `Building point` 306
- `det_method`: `Photo-interpretation` 306
- `damage_gra`: `Possibly damaged` 268; `Damaged` 38
- `obj_type`: `11-Residential Buildings` 305; `995-Unclassified` 1
- `info`: `997-Not Applicable` 306
- `dmg_src_name`: `SPOT-6-7` 273; `GeoEye-1` 33
- `or_src_name`: `WorldView-3` 306

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-built-up/emsr807-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR807](../README.md).
- AOI outlines: `aoi_number` joins [emsr807-analysis-extent](../emsr807-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR807' selects these rows.
