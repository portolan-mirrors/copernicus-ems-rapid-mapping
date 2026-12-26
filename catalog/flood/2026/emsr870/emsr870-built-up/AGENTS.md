# emsr870-built-up: agent guide

EMSR870, Flood in Ecuador (Ecuador), activated 2026-03-11. AOIs: 13 Babahoyo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR870_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 980
- `product_type`: `GRA` 980
- `notation`: `Building point` 980
- `det_method`: `Photo-interpretation` 980
- `damage_gra`: `Damaged` 758; `Possibly damaged` 220; `Destroyed` 2
- `obj_type`: `11-Residential Buildings` 919; `12-Non-residential Buildings` 61
- `info`: `997-Not Applicable` 919; `127-Other non-residential buildings` 61
- `dmg_src_name`: `Legion` 980
- `or_src_name`: `Open Street Map` 980

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-built-up/emsr870-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR870](../README.md).
- AOI outlines: `aoi_number` joins [emsr870-analysis-extent](../emsr870-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR870' selects these rows.
