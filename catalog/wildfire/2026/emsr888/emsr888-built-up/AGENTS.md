# emsr888-built-up: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 20
- `product_type`: `GRA` 20
- `notation`: `Building point` 20
- `det_method`: `Semi-automatic extraction` 20
- `damage_gra`: `Possibly damaged` 20
- `obj_type`: `11-Residential Buildings` 16; `995-Unclassified` 4
- `info`: `997-Not Applicable` 20
- `dmg_src_name`: `Legion` 20
- `or_src_name`: `Sentinel-2` 16; `Open Street Map` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-built-up/emsr888-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- AOI outlines: `aoi_number` joins [emsr888-analysis-extent](../emsr888-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR888' selects these rows.
