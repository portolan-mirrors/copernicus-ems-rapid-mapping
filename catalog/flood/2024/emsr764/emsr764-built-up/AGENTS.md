# emsr764-built-up: agent guide

EMSR764, Flood in Lower Austria, Austria (Austria), activated 2024-09-22. AOIs: 01 Mank, 02 Lilienfeld, 03 Gaming.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR764_AOI01_GRA_PRODUCT_v1.zip`, `EMSR764_AOI02_GRA_PRODUCT_v2.zip`, `EMSR764_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 125
- `product_type`: `GRA` 125
- `notation`: `Building point` 125
- `det_method`: `Photo-interpretation` 125
- `damage_gra`: `Possibly damaged` 117; `Damaged` 6; `Destroyed` 2
- `obj_type`: `995-Unclassified` 85; `11-Residential Buildings` 33; `12-Non-residential Buildings` 7
- `info`: `997-Not Applicable` 121; `1274-Other buildings not elsewhere classified` 2; `123-Wholesale and retail trade buildings` 1; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `WorldView-3` 125
- `or_src_name`: `Open Street Map` 89; `PlanetScope` 30; `WorldView-3` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-built-up/emsr764-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR764](../README.md).
- AOI outlines: `aoi_number` joins [emsr764-analysis-extent](../emsr764-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR764' selects these rows.
