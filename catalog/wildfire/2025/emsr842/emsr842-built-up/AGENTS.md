# emsr842-built-up: agent guide

EMSR842, Wildfire in Spain and Portugal (Spain), activated 2025-09-19. AOIs: 01 Zamora.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR842_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1
- `product_type`: `GRA` 1
- `notation`: `Building point` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `11-Residential Buildings` 1
- `info`: `997-Not Applicable` 1
- `dmg_src_name`: `GeoSat-2` 1
- `or_src_name`: `ESRI World Imagery` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-built-up/emsr842-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR842](../README.md).
- AOI outlines: `aoi_number` joins [emsr842-analysis-extent](../emsr842-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR842' selects these rows.
