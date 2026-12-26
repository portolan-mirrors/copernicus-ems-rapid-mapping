# emsr743-built-up: agent guide

EMSR743, Wildfire in Central Greece, Greece (Greece), activated 2024-07-30. AOIs: 01 Petries.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR743_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 55
- `product_type`: `GRA` 55
- `notation`: `Building point` 55
- `det_method`: `Photo-interpretation` 53; `Not Applicable` 2
- `damage_gra`: `Possibly damaged` 55
- `obj_type`: `11-Residential Buildings` 31; `12-Non-residential Buildings` 24
- `info`: `997-Not Applicable` 31; `1271-Non-residential farm buildings` 15; `127-Other non-residential buildings` 9
- `dmg_src_name`: `GeoEye-1` 55
- `or_src_name`: `ESRI World Imagery` 55

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-built-up/emsr743-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR743](../README.md).
- AOI outlines: `aoi_number` joins [emsr743-analysis-extent](../emsr743-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR743' selects these rows.
