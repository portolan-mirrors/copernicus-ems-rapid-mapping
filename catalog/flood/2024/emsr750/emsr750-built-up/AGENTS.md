# emsr750-built-up: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI01_GRA_PRODUCT_v1.zip`, `EMSR750_AOI02_GRA_MONIT01_v1.zip`, `EMSR750_AOI02_GRA_PRODUCT_v1.zip`, `EMSR750_AOI03_GRA_PRODUCT_v1.zip`, `EMSR750_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,362
- `product_type`: `GRA` 2,362
- `notation`: `Building point` 2,362
- `det_method`: `Photo-interpretation` 2,362
- `damage_gra`: `Possibly damaged` 1,498; `Destroyed` 508; `Damaged` 356
- `obj_type`: `11-Residential Buildings` 2,280; `12-Non-residential Buildings` 82
- `info`: `997-Not Applicable` 2,338; `127-Other non-residential buildings` 24
- `dmg_src_name`: `Pleiades-1A-1B` 2,362
- `or_src_name`: `Open Street Map` 2,204; `Pleiades-1A-1B` 113; `WorldView-3` 45

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-built-up/emsr750-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- AOI outlines: `aoi_number` joins [emsr750-analysis-extent](../emsr750-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR750' selects these rows.
