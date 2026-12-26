# emsr924-built-up: agent guide

EMSR924, Wildfire in Friuli, Italy (Italy), activated 2026-08-16. AOIs: 01 Tolmezzo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR924_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 15
- `product_type`: `GRA` 15
- `notation`: `Building point` 15
- `det_method`: `Not Applicable` 15
- `damage_gra`: `Possibly damaged` 15
- `obj_type`: `12-Non-residential Buildings` 14; `995-Unclassified` 1
- `info`: `1271-Non-residential farm buildings` 14; `997-Not Applicable` 1
- `dmg_src_name`: `Legion` 15
- `or_src_name`: `Open Street Map` 15

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-built-up/emsr924-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR924](../README.md).
- AOI outlines: `aoi_number` joins [emsr924-analysis-extent](../emsr924-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR924' selects these rows.
