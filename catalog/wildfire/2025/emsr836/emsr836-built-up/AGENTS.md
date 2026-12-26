# emsr836-built-up: agent guide

EMSR836, Wildfires in Montenegro (Montenegro), activated 2025-08-15. AOIs: 01 Podgorica Region, 04 Danilovgrad North.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR836_AOI01_GRA_PRODUCT_v2.zip`, `EMSR836_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 349
- `product_type`: `GRA` 349
- `notation`: `Building point` 349
- `det_method`: `Photo-interpretation` 349
- `damage_gra`: `Possibly damaged` 151; `Damaged` 105; `Destroyed` 93
- `obj_type`: `11-Residential Buildings` 334; `12-Non-residential Buildings` 8; `995-Unclassified` 7
- `info`: `997-Not Applicable` 341; `127-Other non-residential buildings` 3; `1251-Industrial buildings` 3; `1280-Cemetery` 2
- `dmg_src_name`: `SPOT-6-7` 349
- `or_src_name`: `Sentinel-2` 342; `Open Street Map` 6; `SPOT-6-7` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-built-up/emsr836-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR836](../README.md).
- AOI outlines: `aoi_number` joins [emsr836-analysis-extent](../emsr836-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR836' selects these rows.
