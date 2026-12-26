# emsr790-built-up: agent guide

EMSR790, Storm in La Reunion, France (France), activated 2025-02-27. AOIs: 02 Saint Denis, 03 Saint Benoit.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR790_AOI02_GRA_PRODUCT_v1.zip`, `EMSR790_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,377
- `product_type`: `GRA` 1,377
- `notation`: `Building point` 1,377
- `det_method`: `Photo-interpretation` 1,376; `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 1,196; `Damaged` 165; `Destroyed` 16
- `obj_type`: `995-Unclassified` 907; `11-Residential Buildings` 354; `12-Non-residential Buildings` 116
- `info`: `997-Not Applicable` 1,261; `127-Other non-residential buildings` 98; `1241-Communication buildings, stations, terminals and associated buildings` 11; `123-Wholesale and retail trade buildings` 7
- `dmg_src_name`: `WorldView-3` 1,377
- `or_src_name`: `Open Street Map` 1,145; `WorldView-3` 232

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-built-up/emsr790-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR790](../README.md).
- AOI outlines: `aoi_number` joins [emsr790-analysis-extent](../emsr790-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR790' selects these rows.
