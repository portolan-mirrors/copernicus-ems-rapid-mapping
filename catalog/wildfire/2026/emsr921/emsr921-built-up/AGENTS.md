# emsr921-built-up: agent guide

EMSR921, Wildfire in Aragon, Spain (Spain), activated 2026-08-15. AOIs: 01 Santa Cruz del la Seros.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR921_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 37
- `product_type`: `GRA` 37
- `notation`: `Building point` 37
- `det_method`: `Photo-interpretation` 37
- `damage_gra`: `Possibly damaged` 30; `Damaged` 7
- `obj_type`: `12-Non-residential Buildings` 28; `995-Unclassified` 8; `11-Residential Buildings` 1
- `info`: `127-Other non-residential buildings` 26; `997-Not Applicable` 9; `1272-Buildings used as places of worship and for religious activities` 2
- `dmg_src_name`: `SPOT-6-7` 37
- `or_src_name`: `SPOT-6-7` 26; `Open Street Map` 11

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-built-up/emsr921-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR921](../README.md).
- AOI outlines: `aoi_number` joins [emsr921-analysis-extent](../emsr921-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR921' selects these rows.
