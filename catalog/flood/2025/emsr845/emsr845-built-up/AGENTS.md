# emsr845-built-up: agent guide

EMSR845, Flood in Mexico (Mexico), activated 2025-10-13. AOIs: 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR845_AOI02_GRA_PRODUCT_v1.zip`, `EMSR845_AOI03_GRA_PRODUCT_v1.zip`, `EMSR845_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,114
- `product_type`: `GRA` 2,114
- `notation`: `Building point` 2,114
- `det_method`: `Photo-interpretation` 2,114
- `damage_gra`: `Possibly damaged` 1,947; `Damaged` 145; `Destroyed` 22
- `obj_type`: `11-Residential Buildings` 2,069; `12-Non-residential Buildings` 45
- `info`: `997-Not Applicable` 2,069; `127-Other non-residential buildings` 36; `1251-Industrial buildings` 9
- `dmg_src_name`: `GeoEye-1` 2,028; `Legion` 86
- `or_src_name`: `Other` 2,114

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-built-up/emsr845-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR845](../README.md).
- AOI outlines: `aoi_number` joins [emsr845-analysis-extent](../emsr845-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR845' selects these rows.
