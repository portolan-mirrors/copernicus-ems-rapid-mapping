# emsr861-built-up: agent guide

EMSR861, Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Spain, Portugal), activated 2026-01-28. AOIs: 22 Cartajima, 24 Jimera de Libar, 25 Alcala del Valle.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR861_AOI22_GRA_PRODUCT_v1.zip`, `EMSR861_AOI24_GRA_PRODUCT_v1.zip`, `EMSR861_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 12
- `product_type`: `GRA` 12
- `notation`: `Building point` 12
- `det_method`: `Photo-interpretation` 12
- `damage_gra`: `Possibly damaged` 12
- `obj_type`: `11-Residential Buildings` 12
- `info`: `997-Not Applicable` 12
- `dmg_src_name`: `Legion` 7; `Pleiades-1A-1B` 5
- `or_src_name`: `WorldView-3` 7; `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-built-up/emsr861-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR861](../README.md).
- AOI outlines: `aoi_number` joins [emsr861-analysis-extent](../emsr861-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR861' selects these rows.
