# emsr853-built-up: agent guide

EMSR853, Flood in  Bolivia (Bolivia), activated 2025-12-16. AOIs: 04 El Torno, 06 Montero.

Layers `builtUpP`, `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR853_AOI04_GRA_MONIT01_v1.zip`, `EMSR853_AOI04_GRA_PRODUCT_v1.zip`, `EMSR853_AOI06_GRA_MONIT01_v1.zip`, `EMSR853_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 405; `builtUpA` 101
- `product_type`: `GRA` 506
- `notation`: `Building point` 405; `Building block` 101
- `det_method`: `Photo-interpretation` 405; `Semi-automatic extraction` 95; `Not Applicable` 6
- `damage_gra`: `Possibly damaged` 469; `Damaged` 37
- `obj_type`: `11-Residential Buildings` 443; `12-Non-residential Buildings` 62; `995-Unclassified` 1
- `info`: `997-Not Applicable` 444; `1251-Industrial buildings` 34; `127-Other non-residential buildings` 24; `1271-Non-residential farm buildings` 2; `123-Wholesale and retail trade buildings` 1; `1262-Museums and libraries` 1
- `dmg_src_name`: `Legion` 408; `WorldView-3` 95; `Pleiades-1A-1B` 3
- `or_src_name`: `Legion` 259; `ESRI World Imagery` 241; `Open Street Map` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-built-up/emsr853-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR853](../README.md).
- AOI outlines: `aoi_number` joins [emsr853-analysis-extent](../emsr853-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR853' selects these rows.
