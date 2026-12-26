# emsr673-built-up: agent guide

EMSR673, Wildfire in western Attica, Greece (Greece), activated 2023-07-18. AOIs: 01 Panakto.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR673_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 319
- `product_type`: `GRA` 319
- `notation`: `Building point` 319
- `det_method`: `Photo-interpretation` 298; `Not Applicable` 21
- `damage_gra`: `Possibly damaged` 284; `Damaged` 29; `Destroyed` 6
- `obj_type`: `11-Residential Buildings` 225; `12-Non-residential Buildings` 94
- `info`: `997-Not Applicable` 319
- `dmg_src_name`: `WorldView-2` 319
- `or_src_name`: `ESRI World Imagery` 319

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-built-up/emsr673-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR673](../README.md).
- AOI outlines: `aoi_number` joins [emsr673-analysis-extent](../emsr673-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR673' selects these rows.
