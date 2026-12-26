# emsr667-built-up: agent guide

EMSR667, Wildfire in Caceres, Spain (Spain), activated 2023-05-19. AOIs: 01 Pinofranqueado.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR667_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `builtUpA` 1
- `product_type`: `GRA` 1
- `notation`: `Building block` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `11-Residential Buildings` 1
- `info`: `997-Not Applicable` 1
- `dmg_src_name`: `SPOT-6-7` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr667/emsr667-built-up/emsr667-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR667](../README.md).
- AOI outlines: `aoi_number` joins [emsr667-analysis-extent](../emsr667-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR667' selects these rows.
