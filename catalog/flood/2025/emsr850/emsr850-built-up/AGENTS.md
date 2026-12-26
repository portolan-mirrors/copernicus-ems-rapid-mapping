# emsr850-built-up: agent guide

EMSR850, Flood in  Albania (Albania), activated 2025-11-19. AOIs: 05 Novosele.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR850_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpA` 1
- `product_type`: `GRA` 1
- `notation`: `Building block` 1
- `det_method`: `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `11-Residential Buildings` 1
- `info`: `997-Not Applicable` 1
- `dmg_src_name`: `PlanetScope` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-built-up/emsr850-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR850](../README.md).
- AOI outlines: `aoi_number` joins [emsr850-analysis-extent](../emsr850-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR850' selects these rows.
