# emsr721-built-up: agent guide

EMSR721, Flood in Lombardy, Italy (Italy), activated 2024-05-16. AOIs: 01 Gorgonzola.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR721_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 27
- `product_type`: `GRA` 27
- `notation`: `Building point` 27
- `det_method`: `Photo-interpretation` 27
- `damage_gra`: `Possibly damaged` 27
- `obj_type`: `995-Unclassified` 18; `12-Non-residential Buildings` 7; `11-Residential Buildings` 2
- `info`: `997-Not Applicable` 20; `123-Wholesale and retail trade buildings` 4; `1251-Industrial buildings` 3
- `dmg_src_name`: `Pleiades-1A-1B` 25; `GeoEye-1` 2
- `or_src_name`: `Open Street Map` 27

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr721/emsr721-built-up/emsr721-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR721](../README.md).
- AOI outlines: `aoi_number` joins [emsr721-analysis-extent](../emsr721-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR721' selects these rows.
