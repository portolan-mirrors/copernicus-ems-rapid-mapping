# emsr914-built-up: agent guide

EMSR914, Wildfire in Serbia (Serbia), activated 2026-08-08. AOIs: 02 Kovin-Deliblato Sands, 04 Lukovo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR914_AOI02_GRA_PRODUCT_v1.zip`, `EMSR914_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 12
- `product_type`: `GRA` 12
- `notation`: `Building point` 12
- `det_method`: `Photo-interpretation` 12
- `damage_gra`: `Possibly damaged` 12
- `obj_type`: `11-Residential Buildings` 7; `995-Unclassified` 5
- `info`: `997-Not Applicable` 12
- `dmg_src_name`: `GeoSat-2` 7; `Legion` 5
- `or_src_name`: `GeoSat-2` 7; `Open Street Map` 3; `SPOT-6-7` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-built-up/emsr914-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR914](../README.md).
- AOI outlines: `aoi_number` joins [emsr914-analysis-extent](../emsr914-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR914' selects these rows.
