# emsr902-built-up: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,059
- `product_type`: `GRA` 1,059
- `notation`: `Building point` 1,059
- `det_method`: `Photo-interpretation` 1,058; `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 488; `Destroyed` 418; `Damaged` 153
- `obj_type`: `995-Unclassified` 978; `11-Residential Buildings` 81
- `info`: `997-Not Applicable` 1,059
- `dmg_src_name`: `Legion` 1,059
- `or_src_name`: `Overture` 966; `Legion` 93

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-built-up/emsr902-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- AOI outlines: `aoi_number` joins [emsr902-analysis-extent](../emsr902-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR902' selects these rows.
