# emsr899-built-up: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,497
- `product_type`: `GRA` 2,497
- `notation`: `Building point` 2,497
- `det_method`: `Photo-interpretation` 2,497
- `damage_gra`: `Possibly damaged` 1,519; `Destroyed` 788; `Damaged` 190
- `obj_type`: `11-Residential Buildings` 1,322; `995-Unclassified` 966; `12-Non-residential Buildings` 209
- `info`: `997-Not Applicable` 2,288; `127-Other non-residential buildings` 209
- `dmg_src_name`: `Legion` 2,497
- `or_src_name`: `Overture` 2,364; `ESRI World Imagery` 133

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-built-up/emsr899-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- AOI outlines: `aoi_number` joins [emsr899-analysis-extent](../emsr899-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR899' selects these rows.
