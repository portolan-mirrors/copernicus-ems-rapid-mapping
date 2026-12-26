# emsr894-built-up: agent guide

EMSR894, Wildfire in Fontainebleau, France (France), activated 2026-07-13. AOIs: 01 Fontainebleau.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR894_AOI01_GRA_MONIT01_v1.zip`, `EMSR894_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2
- `product_type`: `GRA` 2
- `notation`: `Building point` 2
- `det_method`: `Automatic extraction` 1; `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 2
- `obj_type`: `995-Unclassified` 2
- `info`: `997-Not Applicable` 2
- `dmg_src_name`: `Legion` 2
- `or_src_name`: `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-built-up/emsr894-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR894](../README.md).
- AOI outlines: `aoi_number` joins [emsr894-analysis-extent](../emsr894-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR894' selects these rows.
