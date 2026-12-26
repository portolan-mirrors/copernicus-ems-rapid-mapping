# emsr659-built-up: agent guide

EMSR659, Flood in Emilia-Romagna, Italy (Italy), activated 2023-05-03. AOIs: 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR659_AOI01_GRA_PRODUCT_v2.zip`, `EMSR659_AOI02_GRA_PRODUCT_v2.zip`, `EMSR659_AOI03_GRA_PRODUCT_v1.zip`, `EMSR659_AOI04_GRA_PRODUCT_v1.zip`, `EMSR659_AOI05_GRA_PRODUCT_v2.zip`, `EMSR659_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,152
- `product_type`: `GRA` 1,152
- `notation`: `Building point` 1,152
- `det_method`: `Photo-interpretation` 1,152
- `damage_gra`: `Damaged` 721; `Possibly damaged` 428; `Destroyed` 3
- `obj_type`: `995-Unclassified` 667; `11-Residential Buildings` 393; `12-Non-residential Buildings` 92
- `info`: `997-Not Applicable` 1,060; `1251-Industrial buildings` 88; `127-Other non-residential buildings` 2; `1272-Buildings used as places of worship and for religious activities` 2
- `dmg_src_name`: `Aerial Imagery` 1,125; `Pleiades-1A-1B` 27
- `or_src_name`: `Open Street Map` 1,075; `ESRI World Imagery` 76; `Pleiades-1A-1B` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-built-up/emsr659-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR659](../README.md).
- AOI outlines: `aoi_number` joins [emsr659-analysis-extent](../emsr659-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR659' selects these rows.
