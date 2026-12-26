# emsr682-built-up: agent guide

EMSR682, Wildfire in Portbou, Spain (Spain), activated 2023-08-05. AOIs: 01 Portbou.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR682_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 26
- `product_type`: `GRA` 26
- `notation`: `Building point` 26
- `det_method`: `Photo-interpretation` 26
- `damage_gra`: `Possibly damaged` 26
- `obj_type`: `11-Residential Buildings` 15; `12-Non-residential Buildings` 11
- `info`: `997-Not Applicable` 15; `127-Other non-residential buildings` 11
- `dmg_src_name`: `Pleiades-1A-1B` 26
- `or_src_name`: `Open Street Map` 14; `SPOT-6-7` 12

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-built-up/emsr682-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR682](../README.md).
- AOI outlines: `aoi_number` joins [emsr682-analysis-extent](../emsr682-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR682' selects these rows.
