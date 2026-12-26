# emsr663-built-up: agent guide

EMSR663, Flood in Mozambique (Mozambique), activated 2023-05-15. AOIs: 01 Burnett.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR663_AOI01_GRA_PRODUCT_v4.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,538
- `product_type`: `GRA` 1,538
- `notation`: `Building point` 1,538
- `det_method`: `Photo-interpretation` 1,538
- `damage_gra`: `Damaged` 1,073; `Destroyed` 395; `Possibly damaged` 70
- `obj_type`: `11-Residential Buildings` 1,538
- `info`: `997-Not Applicable` 1,538
- `dmg_src_name`: `Pleiades-1A-1B` 1,538
- `or_src_name`: `Pleiades-1A-1B` 1,538

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-built-up/emsr663-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR663](../README.md).
- AOI outlines: `aoi_number` joins [emsr663-analysis-extent](../emsr663-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR663' selects these rows.
