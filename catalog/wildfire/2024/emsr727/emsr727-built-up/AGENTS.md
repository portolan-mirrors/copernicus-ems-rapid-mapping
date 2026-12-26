# emsr727-built-up: agent guide

EMSR727, Wildfires in Guatemala (Guatemala), activated 2024-05-24. AOIs: 04 El Peru.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR727_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpA` 7
- `product_type`: `GRA` 7
- `notation`: `Building block` 7
- `det_method`: `Photo-interpretation` 7
- `damage_gra`: `Possibly damaged` 7
- `obj_type`: `11-Residential Buildings` 7
- `info`: `997-Not Applicable` 7
- `dmg_src_name`: `WorldView-3` 7
- `or_src_name`: `Open Street Map` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-built-up/emsr727-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR727](../README.md).
- AOI outlines: `aoi_number` joins [emsr727-analysis-extent](../emsr727-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR727' selects these rows.
