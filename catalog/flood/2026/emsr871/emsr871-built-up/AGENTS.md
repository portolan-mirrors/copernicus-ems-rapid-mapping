# emsr871-built-up: agent guide

EMSR871, Flood in Abruzzo, Molise and Basilicata regions, Italy (Italy), activated 2026-04-01. AOIs: 01 Romualdi.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR871_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 27
- `product_type`: `GRA` 27
- `notation`: `Building point` 27
- `det_method`: `Photo-interpretation` 27
- `damage_gra`: `Damaged` 14; `Possibly damaged` 13
- `obj_type`: `12-Non-residential Buildings` 18; `11-Residential Buildings` 9
- `info`: `127-Other non-residential buildings` 18; `997-Not Applicable` 9
- `dmg_src_name`: `Legion` 27
- `or_src_name`: `ESRI World Imagery` 27

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-built-up/emsr871-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR871](../README.md).
- AOI outlines: `aoi_number` joins [emsr871-analysis-extent](../emsr871-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR871' selects these rows.
