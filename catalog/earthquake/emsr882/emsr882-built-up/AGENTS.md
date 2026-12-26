# emsr882-built-up: agent guide

EMSR882, Earthquake in the southern Philippines (Philippines), activated 2026-06-11. AOIs: 01 Maasim, 02 Kiamba, 03 Calumpang.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR882_AOI01_GRA_PRODUCT_v1.zip`, `EMSR882_AOI02_GRA_PRODUCT_v1.zip`, `EMSR882_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 107
- `product_type`: `GRA` 107
- `notation`: `Building point` 107
- `det_method`: `Photo-interpretation` 107
- `damage_gra`: `Possibly damaged` 74; `Damaged` 25; `Destroyed` 8
- `obj_type`: `11-Residential Buildings` 100; `12-Non-residential Buildings` 7
- `info`: `997-Not Applicable` 100; `127-Other non-residential buildings` 7
- `dmg_src_name`: `Legion` 89; `WorldView-3` 18
- `or_src_name`: `Overture` 55; `Pleiades Neo` 24; `Open Street Map` 19; `WorldView-3` 5; `ESRI World Imagery` 2; `Legion` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-built-up/emsr882-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR882](../README.md).
- AOI outlines: `aoi_number` joins [emsr882-analysis-extent](../emsr882-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR882' selects these rows.
