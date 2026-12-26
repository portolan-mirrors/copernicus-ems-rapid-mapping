# emsr905-built-up: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 80
- `product_type`: `GRA` 80
- `notation`: `Building block` 80
- `det_method`: `Photo-interpretation` 80
- `damage_gra`: `Possibly damaged` 80
- `obj_type`: `11-Residential Buildings` 78; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 78; `127-Other non-residential buildings` 2
- `dmg_src_name`: `Legion` 80
- `or_src_name`: `Open Street Map` 80

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-built-up/emsr905-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- AOI outlines: `aoi_number` joins [emsr905-analysis-extent](../emsr905-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR905' selects these rows.
