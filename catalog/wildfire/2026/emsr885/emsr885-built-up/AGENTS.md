# emsr885-built-up: agent guide

EMSR885, Wildfire in Aragon, Spain (Spain), activated 2026-06-25. AOIs: 01 San Esteban de Litera.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR885_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `builtUpP` 34
- `product_type`: `GRA` 34
- `notation`: `Building point` 34
- `det_method`: `Photo-interpretation` 34
- `damage_gra`: `Possibly damaged` 34
- `obj_type`: `995-Unclassified` 34
- `info`: `997-Not Applicable` 34
- `dmg_src_name`: `Legion` 34
- `or_src_name`: `ESRI World Imagery` 32; `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr885/emsr885-built-up/emsr885-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR885](../README.md).
- AOI outlines: `aoi_number` joins [emsr885-analysis-extent](../emsr885-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR885' selects these rows.
