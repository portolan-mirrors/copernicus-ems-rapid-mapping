# emsr677-built-up: agent guide

EMSR677, Wildfire in Corfu, Greece (Greece), activated 2023-07-24. AOIs: 01 Kerkira.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR677_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 95
- `product_type`: `GRA` 95
- `notation`: `Building point` 95
- `det_method`: `Photo-interpretation` 95
- `damage_gra`: `Possibly damaged` 66; `Damaged` 29
- `obj_type`: `11-Residential Buildings` 42; `995-Unclassified` 39; `12-Non-residential Buildings` 14
- `info`: `997-Not Applicable` 93; `1272-Buildings used as places of worship and for religious activities` 1; `1274-Other buildings not elsewhere classified` 1
- `dmg_src_name`: `Pleiades-1A-1B` 95
- `or_src_name`: `ESRI World Imagery` 54; `Open Street Map` 41

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-built-up/emsr677-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR677](../README.md).
- AOI outlines: `aoi_number` joins [emsr677-analysis-extent](../emsr677-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR677' selects these rows.
