# emsr893-built-up: agent guide

EMSR893, Wildfire in Island of Korcula, Croatia (Croatia), activated 2026-07-11. AOIs: 01 Korcula.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR893_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 7
- `product_type`: `GRA` 7
- `notation`: `Building point` 7
- `det_method`: `Photo-interpretation` 7
- `damage_gra`: `Possibly damaged` 7
- `obj_type`: `11-Residential Buildings` 7
- `info`: `997-Not Applicable` 7
- `dmg_src_name`: `Legion` 7
- `or_src_name`: `Overture` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr893/emsr893-built-up/emsr893-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR893](../README.md).
- AOI outlines: `aoi_number` joins [emsr893-analysis-extent](../emsr893-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR893' selects these rows.
