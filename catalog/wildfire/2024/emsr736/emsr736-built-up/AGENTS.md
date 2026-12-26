# emsr736-built-up: agent guide

EMSR736, Wildfire in Gjirokastra and Vlora, Albania (Albania), activated 2024-07-10. AOIs: 01 Frashtan.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR736_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 6
- `product_type`: `GRA` 6
- `notation`: `Building point` 6
- `det_method`: `Photo-interpretation` 6
- `damage_gra`: `Possibly damaged` 6
- `obj_type`: `995-Unclassified` 5; `12-Non-residential Buildings` 1
- `info`: `997-Not Applicable` 5; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `SPOT-6-7` 6
- `or_src_name`: `Open Street Map` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-built-up/emsr736-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR736](../README.md).
- AOI outlines: `aoi_number` joins [emsr736-analysis-extent](../emsr736-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR736' selects these rows.
