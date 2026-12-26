# emsr907-built-up: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 145
- `product_type`: `GRA` 145
- `notation`: `Building point` 145
- `det_method`: `Photo-interpretation` 145
- `damage_gra`: `Possibly damaged` 138; `Damaged` 7
- `obj_type`: `11-Residential Buildings` 138; `12-Non-residential Buildings` 7
- `info`: `997-Not Applicable` 138; `1272-Buildings used as places of worship and for religious activities` 4; `1271-Non-residential farm buildings` 3
- `dmg_src_name`: `WorldView-3` 145
- `or_src_name`: `<null>` 145

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-built-up/emsr907-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- AOI outlines: `aoi_number` joins [emsr907-analysis-extent](../emsr907-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR907' selects these rows.
