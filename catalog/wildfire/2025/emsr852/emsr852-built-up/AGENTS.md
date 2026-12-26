# emsr852-built-up: agent guide

EMSR852, Wildfire in New Caledonia (France, New Caledonia), activated 2025-12-07. AOIs: 01 Isle of Pines.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR852_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 49
- `product_type`: `GRA` 49
- `notation`: `Building point` 49
- `det_method`: `Photo-interpretation` 49
- `damage_gra`: `Possibly damaged` 46; `Damaged` 3
- `obj_type`: `11-Residential Buildings` 47; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 47; `1251-Industrial buildings` 2
- `dmg_src_name`: `Legion` 49
- `or_src_name`: `Open Street Map` 49

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-built-up/emsr852-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR852](../README.md).
- AOI outlines: `aoi_number` joins [emsr852-analysis-extent](../emsr852-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR852' selects these rows.
