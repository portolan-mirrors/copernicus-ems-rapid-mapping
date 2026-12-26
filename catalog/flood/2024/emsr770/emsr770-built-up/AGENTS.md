# emsr770-built-up: agent guide

EMSR770, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2024-10-04. AOIs: 01 Konjic, 02 Jablanica, 03 Bakovici.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR770_AOI01_GRA_PRODUCT_v2.zip`, `EMSR770_AOI02_GRA_MONIT01_v1.zip`, `EMSR770_AOI02_GRA_MONIT02_v2.zip`, `EMSR770_AOI02_GRA_PRODUCT_v1.zip`, `EMSR770_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 895
- `product_type`: `GRA` 895
- `notation`: `Building point` 895
- `det_method`: `Photo-interpretation` 681; `Not Applicable` 214
- `damage_gra`: `Possibly damaged` 548; `Damaged` 193; `Destroyed` 154
- `obj_type`: `11-Residential Buildings` 659; `12-Non-residential Buildings` 236
- `info`: `997-Not Applicable` 767; `127-Other non-residential buildings` 128
- `dmg_src_name`: `Pleiades-1A-1B` 665; `SPOT-6-7` 230
- `or_src_name`: `Pleiades-1A-1B` 239; `WorldView-1` 236; `ESRI World Imagery` 230; `Open Street Map` 181; `GeoEye-1` 9

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-built-up/emsr770-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR770](../README.md).
- AOI outlines: `aoi_number` joins [emsr770-analysis-extent](../emsr770-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR770' selects these rows.
