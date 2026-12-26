# emsr933-built-up: agent guide

EMSR933, Flood in Crete, Greece (Greece), activated 2026-10-04. AOIs: 03 Tzermiado.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR933_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5
- `product_type`: `GRA` 5
- `notation`: `Building point` 5
- `det_method`: `Not Applicable` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `11-Residential Buildings` 5
- `info`: `997-Not Applicable` 5
- `dmg_src_name`: `Legion` 5
- `or_src_name`: `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-built-up/emsr933-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR933](../README.md).
- AOI outlines: `aoi_number` joins [emsr933-analysis-extent](../emsr933-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR933' selects these rows.
