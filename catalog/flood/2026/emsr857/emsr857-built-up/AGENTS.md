# emsr857-built-up: agent guide

EMSR857, Flood in  Mozambique and South Africa (Mozambique, South Africa), activated 2026-01-17. AOIs: 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR857_AOI11_GRA_MONIT01_v1.zip`, `EMSR857_AOI11_GRA_PRODUCT_v1.zip`, `EMSR857_AOI12_GRA_PRODUCT_v1.zip`, `EMSR857_AOI13_GRA_MONIT01_v1.zip`, `EMSR857_AOI14_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 4,134
- `product_type`: `GRA` 4,134
- `notation`: `Building point` 4,134
- `det_method`: `Photo-interpretation` 4,134
- `damage_gra`: `Damaged` 3,636; `Possibly damaged` 496; `Destroyed` 2
- `obj_type`: `11-Residential Buildings` 4,134
- `info`: `997-Not Applicable` 4,134
- `dmg_src_name`: `GeoEye-1` 2,448; `WorldView-3` 1,642; `Legion` 44
- `or_src_name`: `Open Street Map` 4,092; `ESRI World Imagery` 42

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-built-up/emsr857-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR857](../README.md).
- AOI outlines: `aoi_number` joins [emsr857-analysis-extent](../emsr857-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR857' selects these rows.
