# emsr873-built-up: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2
- `product_type`: `GRA` 2
- `notation`: `Building point` 2
- `det_method`: `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 2
- `obj_type`: `995-Unclassified` 2
- `info`: `997-Not Applicable` 2
- `dmg_src_name`: `SPOT-6-7` 2
- `or_src_name`: `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-built-up/emsr873-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- AOI outlines: `aoi_number` joins [emsr873-analysis-extent](../emsr873-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR873' selects these rows.
