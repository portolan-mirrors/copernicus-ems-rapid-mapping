# emsr656-built-up: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 188
- `product_type`: `GRA` 188
- `notation`: `Building point` 188
- `det_method`: `Photo-interpretation` 188
- `damage_gra`: `Possibly damaged` 184; `Damaged` 2; `Destroyed` 2
- `obj_type`: `11-Residential Buildings` 171; `995-Unclassified` 17
- `info`: `997-Not Applicable` 188
- `dmg_src_name`: `GeoEye-1` 188
- `or_src_name`: `GeoEye-1` 175; `Open Street Map` 13

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-built-up/emsr656-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- AOI outlines: `aoi_number` joins [emsr656-analysis-extent](../emsr656-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR656' selects these rows.
