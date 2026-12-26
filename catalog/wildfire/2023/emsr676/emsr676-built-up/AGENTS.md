# emsr676-built-up: agent guide

EMSR676, Wildfire in Aigio, Peloponnese, Greece (Greece), activated 2023-07-24. AOIs: 01 Aigio.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR676_AOI01_GRA_MONIT01_v1.zip`, `EMSR676_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 167
- `product_type`: `GRA` 167
- `notation`: `Building point` 167
- `det_method`: `Photo-interpretation` 167
- `damage_gra`: `Possibly damaged` 167
- `obj_type`: `11-Residential Buildings` 139; `12-Non-residential Buildings` 28
- `info`: `997-Not Applicable` 167
- `dmg_src_name`: `Pleiades-1A-1B` 84; `SPOT-6-7` 83
- `or_src_name`: `ESRI World Imagery` 167

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-built-up/emsr676-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR676](../README.md).
- AOI outlines: `aoi_number` joins [emsr676-analysis-extent](../emsr676-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR676' selects these rows.
