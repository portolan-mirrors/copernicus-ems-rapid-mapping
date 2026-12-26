# emsr777-built-up: agent guide

EMSR777, Tropical Storm Sara in Belize (Belize), activated 2024-11-15. AOIs: 03 Benque, 04 Maskall.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR777_AOI03_GRA_PRODUCT_v2.zip`, `EMSR777_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 59
- `product_type`: `GRA` 59
- `notation`: `Building point` 59
- `det_method`: `Photo-interpretation` 43; `Not Applicable` 16
- `damage_gra`: `Damaged` 38; `Possibly damaged` 19; `Destroyed` 2
- `obj_type`: `995-Unclassified` 39; `11-Residential Buildings` 14; `12-Non-residential Buildings` 6
- `info`: `997-Not Applicable` 53; `1263-School, university and research buildings` 5; `123-Wholesale and retail trade buildings` 1
- `dmg_src_name`: `WorldView-3` 59
- `or_src_name`: `Open Street Map` 45; `WorldView-3` 11; `Pleiades-1A-1B` 3

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-built-up/emsr777-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR777](../README.md).
- AOI outlines: `aoi_number` joins [emsr777-analysis-extent](../emsr777-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR777' selects these rows.
