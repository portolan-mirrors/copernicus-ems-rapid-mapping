# emsr782-built-up: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila, 03 Rentapao, 05 Eton.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`, `EMSR782_AOI03_GRA_PRODUCT_v1.zip`, `EMSR782_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 634
- `product_type`: `GRA` 634
- `notation`: `Building point` 634
- `det_method`: `Photo-interpretation` 631; `Not Applicable` 3
- `damage_gra`: `Possibly damaged` 346; `Damaged` 237; `Destroyed` 51
- `obj_type`: `995-Unclassified` 358; `12-Non-residential Buildings` 185; `11-Residential Buildings` 91
- `info`: `997-Not Applicable` 449; `1274-Other buildings not elsewhere classified` 153; `127-Other non-residential buildings` 31; `1271-Non-residential farm buildings` 1
- `dmg_src_name`: `Pleiades Neo` 609; `Pleiades-1A-1B` 25
- `or_src_name`: `Open Street Map` 416; `ESRI World Imagery` 158; `Pleiades Neo` 60

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-built-up/emsr782-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- AOI outlines: `aoi_number` joins [emsr782-analysis-extent](../emsr782-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR782' selects these rows.
