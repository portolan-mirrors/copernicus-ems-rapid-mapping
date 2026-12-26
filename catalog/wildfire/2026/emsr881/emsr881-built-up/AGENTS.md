# emsr881-built-up: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 20
- `product_type`: `GRA` 20
- `notation`: `Building point` 20
- `det_method`: `Photo-interpretation` 20
- `damage_gra`: `Possibly damaged` 20
- `obj_type`: `11-Residential Buildings` 20
- `info`: `997-Not Applicable` 20
- `dmg_src_name`: `Legion` 20
- `or_src_name`: `Open Street Map` 20

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-built-up/emsr881-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- AOI outlines: `aoi_number` joins [emsr881-analysis-extent](../emsr881-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR881' selects these rows.
