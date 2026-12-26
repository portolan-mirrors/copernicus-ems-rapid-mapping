# emsr746-built-up: agent guide

EMSR746, Wildfire in Attica region, Greece (Greece), activated 2024-08-12. AOIs: 01 Varnavas.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR746_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,238
- `product_type`: `GRA` 1,238
- `notation`: `Building point` 1,238
- `det_method`: `Photo-interpretation` 1,238
- `damage_gra`: `Possibly damaged` 1,093; `Destroyed` 111; `Damaged` 34
- `obj_type`: `11-Residential Buildings` 544; `995-Unclassified` 486; `12-Non-residential Buildings` 208
- `info`: `997-Not Applicable` 1,030; `127-Other non-residential buildings` 195; `1272-Buildings used as places of worship and for religious activities` 8; `1271-Non-residential farm buildings` 2; `1261-Public entertainment buildings` 1; `123-Wholesale and retail trade buildings` 1; `1262-Museums and libraries` 1
- `dmg_src_name`: `GeoEye-1` 1,238
- `or_src_name`: `Pleiades-1A-1B` 737; `Open Street Map` 501

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-built-up/emsr746-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR746](../README.md).
- AOI outlines: `aoi_number` joins [emsr746-analysis-extent](../emsr746-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR746' selects these rows.
