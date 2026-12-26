# emsr704-built-up: agent guide

EMSR704, Wildfire in Valencia region, Spain (Spain), activated 2023-11-02. AOIs: 01 Villalonga.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR704_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 29
- `product_type`: `GRA` 29
- `notation`: `Building point` 29
- `det_method`: `Photo-interpretation` 29
- `damage_gra`: `Possibly damaged` 29
- `obj_type`: `11-Residential Buildings` 27; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 29
- `dmg_src_name`: `SkySat` 29
- `or_src_name`: `Open Street Map` 29

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-built-up/emsr704-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR704](../README.md).
- AOI outlines: `aoi_number` joins [emsr704-analysis-extent](../emsr704-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR704' selects these rows.
