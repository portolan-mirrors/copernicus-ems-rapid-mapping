# emsr678-built-up: agent guide

EMSR678, Wildfire in Euboea Prefecture, Greece (Greece), activated 2023-07-24. AOIs: 01 Karistos.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR678_AOI01_GRA_MONIT01_v1.zip`, `EMSR678_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 16
- `product_type`: `GRA` 16
- `notation`: `Building block` 16
- `det_method`: `Not Applicable` 16
- `damage_gra`: `Possibly damaged` 16
- `obj_type`: `11-Residential Buildings` 16
- `info`: `997-Not Applicable` 16
- `dmg_src_name`: `Pleiades-1A-1B` 8; `<null>` 8
- `or_src_name`: `Sentinel-2` 16

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr678/emsr678-built-up/emsr678-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR678](../README.md).
- AOI outlines: `aoi_number` joins [emsr678-analysis-extent](../emsr678-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR678' selects these rows.
