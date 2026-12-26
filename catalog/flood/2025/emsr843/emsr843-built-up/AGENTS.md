# emsr843-built-up: agent guide

EMSR843, Flood in Italy (Italy), activated 2025-09-22. AOIs: 02 Blevio.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR843_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 34
- `product_type`: `GRA` 34
- `notation`: `Building point` 34
- `det_method`: `Photo-interpretation` 34
- `damage_gra`: `Possibly damaged` 26; `Damaged` 8
- `obj_type`: `995-Unclassified` 27; `11-Residential Buildings` 5; `12-Non-residential Buildings` 2
- `info`: `997-Not Applicable` 32; `1242-Garage buildings` 1; `1273-Historic or protected monuments` 1
- `dmg_src_name`: `GeoEye-1` 34
- `or_src_name`: `Open Street Map` 30; `ESRI World Imagery` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-built-up/emsr843-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR843](../README.md).
- AOI outlines: `aoi_number` joins [emsr843-analysis-extent](../emsr843-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR843' selects these rows.
