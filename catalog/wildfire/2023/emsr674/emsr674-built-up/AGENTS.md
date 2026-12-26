# emsr674-built-up: agent guide

EMSR674, Wildfire in Eastern Peloponnese Region, Greece (Greece), activated 2023-07-18. AOIs: 01 Isthmia.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR674_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 157
- `product_type`: `GRA` 157
- `notation`: `Building point` 157
- `det_method`: `Photo-interpretation` 157
- `damage_gra`: `Possibly damaged` 155; `Damaged` 2
- `obj_type`: `11-Residential Buildings` 156; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 156; `1271-Non-residential farm buildings` 1
- `dmg_src_name`: `Pleiades-1A-1B` 157
- `or_src_name`: `ESRI World Imagery` 157

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-built-up/emsr674-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR674](../README.md).
- AOI outlines: `aoi_number` joins [emsr674-analysis-extent](../emsr674-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR674' selects these rows.
