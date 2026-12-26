# emsr733-built-up: agent guide

EMSR733, Wildfire in Attica, Greece (Greece), activated 2024-07-01. AOIs: 01 Katsimidhi, 02 Stamata, 03 Keratea.

Layers `builtUpP`, `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR733_AOI01_GRA_PRODUCT_v1.zip`, `EMSR733_AOI02_GRA_PRODUCT_v1.zip`, `EMSR733_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 142; `builtUpA` 15
- `product_type`: `GRA` 157
- `notation`: `Building point` 142; `Building block` 15
- `det_method`: `Photo-interpretation` 157
- `damage_gra`: `Possibly damaged` 131; `Damaged` 24; `Destroyed` 2
- `obj_type`: `11-Residential Buildings` 157
- `info`: `997-Not Applicable` 157
- `dmg_src_name`: `WorldView-3` 157
- `or_src_name`: `WorldView-3` 142; `ESRI World Imagery` 10; `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-built-up/emsr733-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR733](../README.md).
- AOI outlines: `aoi_number` joins [emsr733-analysis-extent](../emsr733-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR733' selects these rows.
