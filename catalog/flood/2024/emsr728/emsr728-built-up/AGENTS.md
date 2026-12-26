# emsr728-built-up: agent guide

EMSR728, Flood in Germany (Germany), activated 2024-05-30. AOIs: 09 Bogen.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR728_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1
- `product_type`: `GRA` 1
- `notation`: `Building point` 1
- `det_method`: `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `995-Unclassified` 1
- `info`: `997-Not Applicable` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-built-up/emsr728-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR728](../README.md).
- AOI outlines: `aoi_number` joins [emsr728-analysis-extent](../emsr728-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR728' selects these rows.
