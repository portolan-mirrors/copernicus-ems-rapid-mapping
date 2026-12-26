# emsr935-built-up: agent guide

EMSR935, Flood in Alicante-Valencia Regions, Spain (Spain), activated 2026-10-19. AOIs: 02 Gandia.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR935_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 919
- `product_type`: `GRA` 919
- `notation`: `Building point` 919
- `det_method`: `Photo-interpretation` 919
- `damage_gra`: `Possibly damaged` 873; `Damaged` 46
- `obj_type`: `11-Residential Buildings` 915; `12-Non-residential Buildings` 4
- `info`: `997-Not Applicable` 915; `127-Other non-residential buildings` 4
- `dmg_src_name`: `GeoEye-1` 901; `SPOT-6-7` 18
- `or_src_name`: `Overture` 919

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-built-up/emsr935-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR935](../README.md).
- AOI outlines: `aoi_number` joins [emsr935-analysis-extent](../emsr935-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR935' selects these rows.
