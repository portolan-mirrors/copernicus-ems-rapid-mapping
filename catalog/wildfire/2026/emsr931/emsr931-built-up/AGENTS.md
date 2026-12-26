# emsr931-built-up: agent guide

EMSR931, Wildfire in Island of Brac, Croatia (Croatia), activated 2026-09-12. AOIs: 01 Podhume.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR931_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 139
- `product_type`: `GRA` 139
- `notation`: `Building point` 139
- `det_method`: `Photo-interpretation` 139
- `damage_gra`: `Possibly damaged` 125; `Damaged` 14
- `obj_type`: `995-Unclassified` 75; `11-Residential Buildings` 63; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 138; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `WorldView-3` 139
- `or_src_name`: `Open Street Map` 78; `Legion` 61

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-built-up/emsr931-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR931](../README.md).
- AOI outlines: `aoi_number` joins [emsr931-analysis-extent](../emsr931-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR931' selects these rows.
