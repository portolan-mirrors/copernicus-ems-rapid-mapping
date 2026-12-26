# emsr694-built-up: agent guide

EMSR694, Flood in Spain (Spain), activated 2023-09-07. AOIs: 02 Calalberche, 03 El Alamo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR694_AOI02_GRA_PRODUCT_v1.zip`, `EMSR694_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 158
- `product_type`: `GRA` 158
- `notation`: `Building point` 158
- `det_method`: `Photo-interpretation` 158
- `damage_gra`: `Possibly damaged` 130; `Damaged` 25; `Destroyed` 3
- `obj_type`: `11-Residential Buildings` 98; `12-Non-residential Buildings` 57; `995-Unclassified` 3
- `info`: `997-Not Applicable` 138; `1271-Non-residential farm buildings` 16; `1278-Shelter` 4
- `dmg_src_name`: `Pleiades-1A-1B` 158
- `or_src_name`: `Pleiades-1A-1B` 147; `ESRI World Imagery` 6; `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-built-up/emsr694-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR694](../README.md).
- AOI outlines: `aoi_number` joins [emsr694-analysis-extent](../emsr694-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR694' selects these rows.
