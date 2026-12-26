# emsr705-built-up: agent guide

EMSR705, Flood in Tuscany region, Italy (Italy), activated 2023-11-03. AOIs: 04 Quarrata, 06 Montemurlo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR705_AOI04_GRA_PRODUCT_v1.zip`, `EMSR705_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 854
- `product_type`: `GRA` 854
- `notation`: `Building point` 854
- `det_method`: `Photo-interpretation` 854
- `damage_gra`: `Possibly damaged` 732; `Damaged` 122
- `obj_type`: `995-Unclassified` 617; `12-Non-residential Buildings` 214; `11-Residential Buildings` 23
- `info`: `997-Not Applicable` 640; `127-Other non-residential buildings` 131; `1251-Industrial buildings` 77; `1272-Buildings used as places of worship and for religious activities` 4; `1263-School, university and research buildings` 2
- `dmg_src_name`: `Pleiades-1A-1B` 854
- `or_src_name`: `Open Street Map` 724; `ESRI World Imagery` 130

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-built-up/emsr705-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR705](../README.md).
- AOI outlines: `aoi_number` joins [emsr705-analysis-extent](../emsr705-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR705' selects these rows.
